# Robô do Time Tracker em Python (sem Power Automate)

Faz o mesmo que o robô do Power Automate: lê `fila_timetracker.csv`, lança cada horário no
**Lançamento manual** do Time Tracker usando o **Microsoft Edge com o seu login**, confere se o registro
apareceu na lista e grava `retorno_timetracker.csv`, que o sistema lê sozinho.

- Não usa a API do Azure DevOps, não guarda senha e não precisa de administrador.
- Usa o Edge que já está instalado: **não baixa navegador**.
- Mantém um perfil próprio do Edge em `C:\Users\<você>\RoboTimeTracker\perfil_edge` (fora do OneDrive; o login e o MFA ficam salvos ali, só no seu PC).

## 1. Verificar o Python
No Prompt de Comando: `python --version` (precisa ser 3.9 ou mais novo).
Se não existir, peça à TI ou instale pela Microsoft Store ("Python 3.12"), **se a política da empresa permitir**.

## 2. Gravar o robô na pasta
No sistema: **Configurações → Azure DevOps · Time Tracker e robô**
1. Em **Robô usado neste computador**, escolha **Python + Playwright**.
2. Clique em **Gravar robô e agendamento na pasta do robô**. Na pasta do robô aparecem:
   `robo_timetracker.py`, `Instalar_Playwright.bat`, `Rodar_Robo_TimeTracker.bat`,
   `Descobrir_Campos.bat` e `Agendar_Robo_TimeTracker.bat`.

## 3. Primeira vez
1. Dois cliques em **Instalar_Playwright.bat** (`pip install --user playwright`; precisa de acesso ao PyPI —
   se a rede bloquear, é o único ponto que depende da TI).
2. Com algum lançamento na fila, dois cliques em **Descobrir_Campos.bat**. Ele abre o Edge, pede login
   (faça login normalmente, com MFA), abre a 1ª Task, a aba Time Tracker, e grava `descoberta.txt` e
   `descoberta.png`. **Me mande esses dois arquivos** para eu ajustar os nomes dos campos, se for preciso.
3. Teste sem salvar: no Prompt de Comando, na pasta do robô, `python robo_timetracker.py --simular`
   (preenche os campos e não clica em SALVAR).

## 4. Uso
- **No sistema:** Relatórios → Horas → **Enviar selecionados**.
- **Na pasta do robô:** dois cliques em **Rodar_Robo_TimeTracker.bat**.
- O sistema atualiza as situações sozinho (OK, já existia, não confirmado, erro com print, login).

Agendado: dois cliques em **Agendar_Robo_TimeTracker.bat** uma vez (segunda a sexta, no horário escolhido).
No modo agendado o robô não espera login: se o DevOps pedir, ele grava `LOGIN` e o sistema avisa.

## Task encontrada ou criada automaticamente
Se o lançamento não tiver o ID da Task, o robô usa a **User Story** da classificação (Epic › Feature › User Story):
1. abre a User Story no DevOps e procura, nos itens vinculados, a Task cujo **título é o número do chamado**;
2. se não existir (e a opção estiver ligada em Configurações), cria a Task como **filha** da User Story pelo formulário
   (*Add link › New item › Child › Task › Title*), salva e confere que ela apareceu;
3. devolve o ID ao sistema, que passa a lembrar a Task daquele chamado; depois lança as horas.

Para isso, a User Story precisa do **#ID** na estrutura (Configurações › Estrutura do Azure DevOps), por exemplo
`    Comissionamento / Integração / Retrofit SCADA #123456` — o ID é o número que aparece ao abrir a User Story.
O robô nunca cria a mesma Task duas vezes na mesma execução. Se a Task for criada mas não aparecer na User Story,
ele para aquele lançamento e pede conferência.

Se os textos do formulário do seu DevOps forem diferentes (ex.: em português), ajuste em `config_robo.json`:
`devops_add_link`, `devops_novo_item`, `devops_tipo_link`, `devops_tipo_item`, `devops_campo_titulo`, `devops_ok`, `devops_salvar`.
Para conferir, rode `python robo_timetracker.py --descobrir <link da User Story>` e envie o `descoberta.txt`.

## 5. Ajustes sem mexer no código
Na primeira execução é criado `config_robo.json`:

| Chave | Para que serve |
|---|---|
| `aba_time_tracker`, `botao_lancamento`, `botao_salvar` | textos da aba e dos botões |
| `campo_data`, `campo_inicio`, `campo_fim`, `campo_anotacoes` | rótulos dos campos |
| `tentativas`, `espera_ms` | novas tentativas e tempo de espera |
| `pasta_fila` | se a fila estiver em outra pasta |

## Segurança
- O robô só faz o que você faria na tela, com a sua conta e as suas permissões.
- Antes de lançar, confere se o registro já existe (não lança em dobro) e, depois de salvar, confere de novo.
