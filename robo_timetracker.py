# -*- coding: utf-8 -*-
"""
Robô do Time Tracker (Azure DevOps) — Comissionamento SCADA · Energisa PB
--------------------------------------------------------------------------
Lê a fila gerada pelo sistema (fila_timetracker.csv), faz o "Lançamento manual"
em cada Task usando o Microsoft Edge com o SEU login, confere o lançamento e
grava o resultado em retorno_timetracker.csv (o sistema lê esse arquivo sozinho).

Não usa a API do Azure DevOps, não guarda senha e não precisa de administrador.

Uso:
  python robo_timetracker.py               lança a fila (espera você fazer login se for preciso)
  python robo_timetracker.py --agendado    igual, mas não espera login: grava LOGIN e para
  python robo_timetracker.py --descobrir [link]  abre a Task (do link ou a 1ª da fila) e gera descoberta.txt + descoberta.png
                                           (mande esses arquivos se o robô não achar os campos)
  python robo_timetracker.py --simular     faz tudo, menos clicar em SALVAR
"""
import csv, os, re, sys, time, json, datetime, traceback
from urllib.parse import urlparse

PASTA = os.path.dirname(os.path.abspath(__file__))
CFG_PADRAO = {
    "pasta_fila": PASTA,                    # pasta escolhida no sistema como "Pasta do robô"
    "perfil_edge": os.path.join(os.path.expanduser("~"), "RoboTimeTracker", "perfil_edge"),   # perfil exclusivo do robô, fora do OneDrive (login fica salvo aqui)
    "tentativas": 3,
    "espera_ms": 30000,
    "aba_time_tracker": "Time Tracker",
    "botao_lancamento": "LANÇAMENTO MANUAL",
    "botao_salvar": "SALVAR",
    "campo_data": "Data",
    "campo_inicio": "Início",
    "campo_fim": "Fim",
    "campo_anotacoes": "Anotações",
    "minutos_espera_login": 5,
    "navegador": "msedge",
    "dominio_devops": "",         # vazio = descobre pelo link da Task (ex.: devops.energisa.com.br)
    "devops_add_link": "Add link",        # textos do formulário do Azure DevOps (criação da Task)
    "devops_novo_item": "New item",
    "devops_tipo_link": "Child",
    "devops_tipo_item": "Task",
    "devops_campo_titulo": "Title",
    "devops_ok": "OK",
    "devops_salvar": "Save"
}
FILA, RET = "fila_timetracker.csv", "retorno_timetracker.csv"
MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]

def carregar_cfg():
    p = os.path.join(PASTA, "config_robo.json")
    cfg = dict(CFG_PADRAO)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f: cfg.update(json.load(f))
        if os.path.normcase(cfg.get("perfil_edge", "")) == os.path.normcase(os.path.join(PASTA, "perfil_edge")):
            cfg["perfil_edge"] = CFG_PADRAO["perfil_edge"]       # versão antiga guardava o perfil na pasta do robô
    else:
        with open(p, "w", encoding="utf-8") as f: json.dump(CFG_PADRAO, f, ensure_ascii=False, indent=2)
    return cfg

def agora(): return datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

def ler_fila(cfg):
    p = os.path.join(cfg["pasta_fila"], FILA)
    if not os.path.exists(p): return []
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.DictReader(f, delimiter=";") if (r.get("id") or "").strip()]

def ja_feitos(cfg):
    """ids que não devem ser lançados de novo: OK/JA_EXISTE sempre; NAO_CONFIRMADO só se a fila não foi regravada depois."""
    p = os.path.join(cfg["pasta_fila"], RET); feitos = set()
    try: fila_em = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(cfg["pasta_fila"], FILA)))
    except OSError: fila_em = None
    if os.path.exists(p):
        with open(p, encoding="utf-8-sig", newline="") as f:
            for l in csv.reader(f, delimiter=";"):
                if len(l) < 2: continue
                st = l[1].strip().upper()
                if st in ("OK", "JA_EXISTE"): feitos.add(l[0].strip())
                elif st == "NAO_CONFIRMADO":
                    try: quando = datetime.datetime.strptime(l[3].strip(), "%d/%m/%Y %H:%M:%S")
                    except (IndexError, ValueError): quando = None
                    if not (fila_em and quando and fila_em > quando): feitos.add(l[0].strip())
    return feitos

def gravar(cfg, id_, status, msg="", print_=""):
    p = os.path.join(cfg["pasta_fila"], RET); novo = not os.path.exists(p)
    with open(p, "a", encoding="utf-8", newline="") as f:
        if novo: f.write("id;status;mensagem;datahora;print\r\n")
        msg = str(msg).replace(";", ",").replace("\r", " ").replace("\n", " ")[:300]
        f.write(f"{id_};{status};{msg};{agora()};{print_}\r\n")
    print(f"  -> {status} {msg}")

def formas_data(d):
    """'09/12/2026' -> textos possíveis da data na lista de registros"""
    try: dt = datetime.datetime.strptime(d.strip(), "%d/%m/%Y")
    except ValueError: return [d.strip().lower()]
    return [d.strip(), dt.strftime("%Y-%m-%d"), f"{dt.day} de {MESES[dt.month-1]}", f"{dt.day:02d} de {MESES[dt.month-1]}",
            dt.strftime("%d/%m"), f"{dt.day} {MESES[dt.month-1][:3]}"]

# ---------------------------------------------------------------- navegador
def achar_frame(page, cfg, timeout_ms):
    """O Time Tracker é uma extensão e roda dentro de um iframe: procura o frame que tem o botão de lançamento."""
    fim = time.time() + timeout_ms / 1000
    alvo = cfg["botao_lancamento"].lower()
    while time.time() < fim:
        for fr in page.frames:
            try:
                if fr.get_by_text(re.compile(re.escape(cfg["botao_lancamento"]), re.I)).count() > 0: return fr
            except Exception: pass
        page.wait_for_timeout(500)
    raise RuntimeError(f"botão '{cfg['botao_lancamento']}' não encontrado (a aba do Time Tracker abriu?)")

def abrir_time_tracker(page, cfg, url):
    page.goto(url, wait_until="domcontentloaded", timeout=cfg["espera_ms"])
    precisa_login(page, cfg, esperar=False, falhar=True)
    aba = page.get_by_role("tab", name=re.compile(cfg["aba_time_tracker"], re.I))
    try: aba.first.click(timeout=cfg["espera_ms"])
    except Exception: page.get_by_text(re.compile(cfg["aba_time_tracker"], re.I)).first.click(timeout=cfg["espera_ms"])
    return achar_frame(page, cfg, cfg["espera_ms"])

def linhas_registros(fr):
    txt = []
    for sel in ["table tr", "[role=row]", ".grid-row", "li"]:
        try:
            loc = fr.locator(sel)
            if loc.count(): txt = [t.strip().lower() for t in loc.all_inner_texts() if t.strip()]; break
        except Exception: pass
    return txt

def existe(fr, item):
    ini, fim, datas = item["inicio"].strip(), item["fim"].strip(), [x.lower() for x in formas_data(item["data"])]
    for l in linhas_registros(fr):
        if ini in l and fim in l and any(d in l for d in datas): return True
    return False

def preencher(fr, cfg, rotulo, valor):
    campo = None
    for tentativa in (lambda: fr.get_by_label(re.compile(rotulo, re.I)),
                      lambda: fr.get_by_placeholder(re.compile(rotulo, re.I)),
                      lambda: fr.locator(f"xpath=//*[normalize-space(text())='{rotulo}']/following::input[1] | //*[normalize-space(text())='{rotulo}']/following::textarea[1]")):
        try:
            c = tentativa()
            if c.count(): campo = c.first; break
        except Exception: pass
    if campo is None: raise RuntimeError(f"campo '{rotulo}' não encontrado")
    tipo = (campo.get_attribute("type") or "").lower()
    if tipo == "date":
        valor = datetime.datetime.strptime(valor, "%d/%m/%Y").strftime("%Y-%m-%d")
    campo.click(); campo.fill("")
    try: campo.fill(valor)
    except Exception: campo.press_sequentially(valor, delay=40)
    if (campo.input_value() or "").strip() == "" and valor:    # campos com máscara
        campo.press_sequentially(valor, delay=60)

def clicar(fr, texto, timeout):
    b = fr.get_by_role("button", name=re.compile(texto, re.I))
    if b.count() == 0: b = fr.get_by_text(re.compile(texto, re.I))
    b.first.click(timeout=timeout)

def logado(url, cfg):
    u = url.lower()
    if any(x in u for x in ("login.microsoftonline", "login.live", "/_signin", "aex.dev.azure.com", "vssps.visualstudio.com", "adfs")): return False
    dom = (cfg.get("dominio_devops") or cfg.get("_dominio") or "").lower()
    return bool(dom) and dom in u

def precisa_login(page, cfg, esperar, falhar=False):
    if logado(page.url, cfg): return False
    if not esperar:
        if falhar: raise LoginNecessario()
        return True
    print(f"\n>>> Faça login no Azure DevOps na janela do Edge que abriu (até {cfg['minutos_espera_login']} min)...")
    try:
        page.wait_for_url(lambda u: logado(u, cfg), timeout=cfg["minutos_espera_login"] * 60000)
        page.wait_for_load_state("domcontentloaded"); return False
    except Exception: return True

class LoginNecessario(Exception): pass

# ---------------------------------------------------------------- Task dentro da User Story
def id_de(href):
    m = re.search(r"/_workitems/edit/(\d+)", href or "") or re.search(r"[?&]id=(\d+)", href or "")
    return m.group(1) if m else ""

def achar_task(page, chamado, story_id):
    """Procura, na página da User Story, um item vinculado cujo título é o número do chamado."""
    pad = re.compile(r"(^|\D)" + re.escape(chamado) + r"(\D|$)")
    for fr in page.frames:
        try:
            for a in fr.locator("a[href*='/_workitems/edit/'], a[href*='workitem=']").all():
                tid = id_de(a.get_attribute("href"))
                if not tid or tid == story_id: continue
                txt = a.evaluate("e => (e.closest('[role=row], tr, li, .la-item, .work-item-link') || e).innerText || ''")
                if pad.search(txt.replace(tid, " ")): return tid
        except Exception: pass
    return ""

def abrir_story(page, cfg, item):
    page.goto(item["user_story_url"], wait_until="domcontentloaded", timeout=cfg["espera_ms"])
    precisa_login(page, cfg, esperar=False, falhar=True)
    page.wait_for_timeout(3000)

def criar_task(page, cfg, item):
    """Cria a Task como filha da User Story pelo formulário (Add link › New item)."""
    clicar(page, cfg["devops_add_link"], cfg["espera_ms"]); page.wait_for_timeout(700)
    clicar(page, cfg["devops_novo_item"], cfg["espera_ms"]); page.wait_for_timeout(1200)
    for rotulo, valor in (("Link type", cfg["devops_tipo_link"]), ("Work item type", cfg["devops_tipo_item"])):
        try:
            c = page.get_by_label(re.compile(rotulo, re.I)).first
            if c.count():
                tag = c.evaluate("e => e.tagName")
                if tag == "SELECT": c.select_option(label=valor)
                else: c.click(); c.fill(valor); c.press("Enter")
        except Exception: pass
    preencher(page, cfg, cfg["devops_campo_titulo"], item["chamado"])
    clicar(page, cfg["devops_ok"], cfg["espera_ms"]); page.wait_for_timeout(2500)
    try: clicar(page, cfg["devops_salvar"], 8000)
    except Exception: page.keyboard.press("Control+S")
    page.wait_for_timeout(3000)

def resolver_task(page, cfg, item, cache, simular):
    """Devolve (id_da_task, 'ENCONTRADA'|'CRIADA'). Usa a User Story da fila; nunca cria duas vezes a mesma Task."""
    sid = (item.get("user_story_id") or "").strip(); ch = (item.get("chamado") or "").strip()
    if not sid or not item.get("user_story_url"): raise RuntimeError("sem Task e sem #ID da User Story (Configurações › Estrutura do Azure DevOps)")
    chave = (sid, ch)
    if chave in cache: return cache[chave], "ENCONTRADA"
    abrir_story(page, cfg, item)
    tid = achar_task(page, ch, sid)
    if tid: cache[chave] = tid; return tid, "ENCONTRADA"
    if (item.get("criar_task") or "1") != "1": raise RuntimeError(f"Task {ch} não encontrada na User Story {sid} (criação desligada nas Configurações)")
    if simular: raise RuntimeError(f"Simulação: a Task {ch} não existe na User Story {sid} e seria criada")
    criar_task(page, cfg, item)
    abrir_story(page, cfg, item)
    tid = achar_task(page, ch, sid)
    if not tid: raise RuntimeError(f"a Task {ch} foi criada mas não apareceu na User Story {sid}: confira no DevOps antes de rodar de novo")
    cache[chave] = tid; return tid, "CRIADA"


def lancar(page, cfg, item, simular):
    fr = abrir_time_tracker(page, cfg, item["url"])
    page.wait_for_timeout(1500)
    if existe(fr, item): return "JA_EXISTE", "Registro já existia na Task"
    clicar(fr, cfg["botao_lancamento"], cfg["espera_ms"]); page.wait_for_timeout(800)
    preencher(fr, cfg, cfg["campo_data"], item["data"])
    preencher(fr, cfg, cfg["campo_inicio"], item["inicio"])
    preencher(fr, cfg, cfg["campo_fim"], item["fim"])
    if (item.get("anotacoes") or "").strip(): preencher(fr, cfg, cfg["campo_anotacoes"], item["anotacoes"][:300])
    if simular:
        page.wait_for_timeout(1500); return "ERRO", "Simulação: campos preenchidos, SALVAR não clicado"
    clicar(fr, cfg["botao_salvar"], cfg["espera_ms"])
    for _ in range(12):                          # até ~6 s para o registro aparecer
        page.wait_for_timeout(500)
        if existe(fr, item): return "OK", ""
    return "NAO_CONFIRMADO", "Registro não apareceu na lista após salvar"

def descobrir(page, cfg, url):
    out = [f"URL: {url}"]
    page.goto(url, wait_until="domcontentloaded"); page.wait_for_timeout(4000)
    try: page.get_by_text(re.compile(cfg["aba_time_tracker"], re.I)).first.click(timeout=15000); page.wait_for_timeout(5000)
    except Exception as e: out.append(f"!! aba '{cfg['aba_time_tracker']}' não encontrada: {e}")
    for i, fr in enumerate(page.frames):
        out.append(f"\n=== FRAME {i}: {fr.url}")
        try:
            for b in fr.locator("button, [role=button], [role=tab]").all()[:60]: out.append("  botão: " + (b.inner_text() or "").strip().replace("\n", " ")[:80])
            for c in fr.locator("input, textarea, select").all()[:60]:
                out.append(f"  campo: type={c.get_attribute('type')} id={c.get_attribute('id')} name={c.get_attribute('name')} placeholder={c.get_attribute('placeholder')} aria-label={c.get_attribute('aria-label')}")
            for t in linhas_registros(fr)[:15]: out.append("  linha: " + t.replace("\n", " | ")[:160])
            for a in fr.locator("a[href*='/_workitems/edit/']").all()[:40]: out.append(f"  item: {id_de(a.get_attribute('href'))} = " + (a.inner_text() or "").strip().replace("\n", " ")[:80])
        except Exception as e: out.append(f"  (erro ao ler: {e})")
    page.screenshot(path=os.path.join(PASTA, "descoberta.png"), full_page=True)
    with open(os.path.join(PASTA, "descoberta.txt"), "w", encoding="utf-8") as f: f.write("\n".join(out))
    print("descoberta.txt e descoberta.png gravados em", PASTA)

def main():
    args = set(sys.argv[1:]); cfg = carregar_cfg()
    agendado, simular = "--agendado" in args, "--simular" in args
    fila = ler_fila(cfg)
    url_desc = next((a for a in sys.argv[1:] if a.lower().startswith("http")), "")
    if "--descobrir" in args and not url_desc:
        url_desc = fila[0]["url"] if fila else input("Cole o link da Task do DevOps e pressione Enter: ").strip()
    if "--descobrir" not in args:
        if not fila:
            print(f"Fila vazia: nada a lançar.\nO robô procurou {FILA} em: {cfg['pasta_fila']}\n"
                  "No sistema, confira se a 'Pasta do robô' é esta mesma pasta e clique de novo em Enviar selecionados."); return
        feitos = ja_feitos(cfg); pend = [i for i in fila if i["id"] not in feitos]
        print(f"Pasta: {cfg['pasta_fila']}\n{len(fila)} na fila, {len(pend)} a lançar" + (f" ({len(fila)-len(pend)} já resolvido(s) no retorno)" if len(fila)!=len(pend) else "") + ".")
        if not pend: return
    url_ref = url_desc if "--descobrir" in args else next((u for i in pend for u in (i.get("url"), i.get("user_story_url")) if u), "")
    if not url_ref:
        print("A fila não tem link de Task nem de User Story. No sistema, informe a Task ou o #ID da User Story e envie de novo."); return
    cfg["_dominio"] = urlparse(url_ref).netloc.lower()
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.join(cfg["pasta_fila"], "prints"), exist_ok=True)
    with sync_playwright() as p:
        try:
            ctx = p.chromium.launch_persistent_context(cfg["perfil_edge"], channel=cfg["navegador"] or None, executable_path=cfg.get("executavel") or None,
                                                       headless=False, chromium_sandbox=True, viewport={"width": 1400, "height": 900})
        except Exception as e:
            if "sess" in str(e) or "closed" in str(e).lower():
                print("\n!! Já existe uma janela do Edge aberta pelo robô (perfil do robô).\n"
                      "   Feche TODAS as janelas do Edge que o robô abriu (as que mostram o aviso '--no-sandbox' ou o perfil do robô)\n"
                      "   e rode de novo. Se não achar nenhuma, abra o Gerenciador de Tarefas e finalize os processos 'Microsoft Edge'\n"
                      "   que estiverem sobrando, ou reinicie o computador.")
                if "--agendado" not in args: input("\nPressione Enter para fechar.")
                return
            raise
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.on("dialog", lambda d: d.accept())
        try:
            if "--descobrir" in args:
                page.goto(url_desc, wait_until="domcontentloaded"); page.wait_for_timeout(2000)
                if precisa_login(page, cfg, esperar=True): print("Login não concluído."); return
                descobrir(page, cfg, url_desc); return
            page.goto(url_ref, wait_until="domcontentloaded", timeout=cfg["espera_ms"]); page.wait_for_timeout(2000)
            if precisa_login(page, cfg, esperar=not agendado):
                gravar(cfg, "*", "LOGIN", "O Azure DevOps pediu login"); return
            cache_task = {}
            for n, item in enumerate(pend, 1):
                print(f"[{n}/{len(pend)}] {('Task ' + item['task']) if item.get('task') else ('Chamado ' + item.get('chamado',''))} · {item['data']} {item['inicio']}-{item['fim']}")
                erro = ""
                if not (item.get("task") or "").strip():
                    try:
                        tid, como = resolver_task(page, cfg, item, cache_task, simular)
                        gravar(cfg, item["id"], "TASK", tid, como)
                        item["task"] = tid; item["url"] = item["user_story_url"].split("/_workitems/edit/")[0] + "/_workitems/edit/" + tid
                    except LoginNecessario:
                        gravar(cfg, "*", "LOGIN", "O Azure DevOps pediu login no meio da execução"); return
                    except Exception as e:
                        nome = re.sub(r"[^\w\-]", "_", item["id"]) + ".png"
                        try: page.screenshot(path=os.path.join(cfg["pasta_fila"], "prints", nome), full_page=True)
                        except Exception: nome = ""
                        gravar(cfg, item["id"], "ERRO", f"Task: {e}".split("\n")[0], nome); continue
                for t in range(1, int(cfg["tentativas"]) + 1):
                    try:
                        st, msg = lancar(page, cfg, item, simular); gravar(cfg, item["id"], st, msg); break
                    except LoginNecessario:
                        gravar(cfg, "*", "LOGIN", "O Azure DevOps pediu login no meio da execução"); return
                    except Exception as e:
                        erro = f"{type(e).__name__}: {e}".split("\n")[0]; print(f"  tentativa {t} falhou: {erro}"); page.wait_for_timeout(3000)
                else:
                    nome = re.sub(r"[^\w\-]", "_", item["id"]) + ".png"
                    try: page.screenshot(path=os.path.join(cfg["pasta_fila"], "prints", nome), full_page=True)
                    except Exception: nome = ""
                    gravar(cfg, item["id"], "ERRO", erro, nome)
        finally:
            ctx.close()
    print("Concluído. Volte ao sistema: o retorno é lido automaticamente.")

if __name__ == "__main__":
    try: main()
    except Exception:
        traceback.print_exc()
        if "--agendado" not in sys.argv: input("\nErro inesperado. Pressione Enter para fechar.")
