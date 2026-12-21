# Sistema de Comissionamento SCADA · Energisa

Aplicação web para elaborar os **Relatórios de Comissionamento** da equipe SCADA (GEAT), substituindo o preenchimento manual da planilha Excel.

**Versão:** 2.26.0 · **Tipo:** página única (HTML + JavaScript), sem servidor e sem banco de dados externo.

---

## ⚠️ Antes de publicar: confidencialidade

O arquivo `index.html` contém, embutidos:

- o **caderno de testes** completo (153 procedimentos do comissionamento de religadores);
- o **modelo da planilha** de comissionamento da Energisa;
- a **logo** do Grupo Energisa.

No plano gratuito do GitHub, o GitHub Pages só funciona com **repositório público**, o que deixa esse conteúdo acessível a qualquer pessoa na internet.

Antes de publicar, confirme com a coordenação ou a Segurança da Informação qual opção é permitida:

| Opção | Quem acessa | Requisito |
|---|---|---|
| Repositório **público** + Pages | Qualquer pessoa com o link | Conta gratuita |
| Repositório **privado** + Pages | Qualquer pessoa com o link (o código fica oculto, a página não) | GitHub Pro, Team ou Enterprise |
| Pages com **acesso restrito** à organização | Só membros autenticados da organização | GitHub Enterprise Cloud |
| **Sem GitHub:** o arquivo numa pasta do SharePoint | Só quem tem acesso à pasta | Nenhum |

> Nenhum dado de relatório vai para o GitHub. Rascunhos ficam no navegador de cada pessoa, e os relatórios concluídos vão para a pasta do SharePoint da equipe.

---

## Conteúdo do pacote

```
├── index.html               ← o sistema completo (bibliotecas, fonte, logo e modelo Excel embutidos)
├── README.md                ← este arquivo
├── CHANGELOG.md             ← histórico de versões
├── .nojekyll                ← faz o GitHub Pages servir os arquivos sem processamento
└── docs/
    ├── GUIA_RAPIDO.md       ← guia de uso para a equipe
    └── catalogo_v1.0.json   ← catálogo de testes original (referência para revisões)
```

O `index.html` não depende de internet nem de CDN: tudo o que ele usa está dentro do próprio arquivo.

---

## Publicar no GitHub Pages

### 1. Criar o repositório
1. Em github.com, clique em **New repository**.
2. Nome sugerido: `comissionamento-scada`.
3. Escolha a visibilidade conforme a seção de confidencialidade acima.
4. Clique em **Create repository**.

### 2. Enviar os arquivos
**Pelo navegador (mais simples):**
1. No repositório criado, clique em **uploading an existing file** (ou **Add file › Upload files**).
2. Arraste **todo o conteúdo** desta pasta (`index.html`, `README.md`, `CHANGELOG.md`, `.nojekyll` e a pasta `docs`).
3. Clique em **Commit changes**.

> O arquivo `.nojekyll` começa com ponto e pode ficar oculto no Windows. Se não aparecer ao arrastar, ative **Exibir › Itens ocultos** no Explorador, ou crie-o depois no GitHub em **Add file › Create new file**, com o nome `.nojekyll` e o conteúdo vazio.

**Pelo Git (linha de comando):**
```bash
git clone https://github.com/<usuario-ou-organizacao>/comissionamento-scada.git
cd comissionamento-scada
# copie para cá o conteúdo deste pacote
git add .
git commit -m "Sistema de Comissionamento SCADA v2.3.0"
git push
```

### 3. Ativar o GitHub Pages
1. No repositório, vá em **Settings › Pages**.
2. Em **Source**, escolha **Deploy from a branch**.
3. Em **Branch**, escolha `main` e a pasta `/ (root)`. Clique em **Save**.
4. Aguarde de 1 a 2 minutos. O endereço aparece no topo da página:
   `https://<usuario-ou-organizacao>.github.io/comissionamento-scada/`

### 4. Divulgar para a equipe
- Envie o endereço e o `docs/GUIA_RAPIDO.md`.
- Peça para todos abrirem **sempre pelo mesmo endereço**, no **Edge** ou no **Chrome**.

---

## Pontos importantes para quem usa

- **Os rascunhos ficam no navegador e são separados por endereço.** Relatórios criados abrindo o arquivo pelo computador (`file://…`) não aparecem no endereço do GitHub Pages, e vice-versa. Para levar rascunhos de um para o outro: **Configurações › Exportar backup completo** na origem e **Restaurar backup** no destino.
- **A pasta do SharePoint precisa ser vinculada de novo** ao abrir pelo novo endereço: **Configurações › Pasta do SharePoint › Vincular pasta**.
- **Navegador:** Edge ou Chrome. Outros navegadores não gravam na pasta do SharePoint.

---

## Atualizar para uma nova versão

1. Substitua o `index.html` no repositório pelo novo arquivo (**Add file › Upload files**, ou `git push`).
2. Altere a versão em `const APP_VER` no início do script do `index.html`, se ainda não tiver sido alterada.
3. Registre a mudança no `CHANGELOG.md`.
4. O GitHub Pages publica sozinho em 1 a 2 minutos. Peça à equipe para recarregar a página com **Ctrl + F5**.

Os dados dos usuários (rascunhos e configurações) **não são afetados** pela atualização, desde que o endereço continue o mesmo.

---

## Arquitetura (para manutenção)

| Item | Solução |
|---|---|
| Interface | HTML, CSS e JavaScript puro, em arquivo único |
| Armazenamento local | IndexedDB do navegador (rascunhos, modelos, configurações) |
| Publicação dos relatórios | File System Access API gravando na pasta do SharePoint sincronizada pelo OneDrive |
| Estrutura no SharePoint | `Comissionamentos / EMPRESA / nº do chamado / Relatorio_<chamado>.pdf, Dados_<chamado>.xlsx, Dados_<chamado>.json` |
| Excel | ExcelJS sobre o modelo original da planilha (embutido) |
| PDF | jsPDF + AutoTable |
| Fonte | Plus Jakarta Sans (embutida) |
| Integração com ADMS | Nenhuma: os eventos são colados ou digitados manualmente |

---

## Responsável

Equipe SCADA · GEAT · Energisa Paraíba
