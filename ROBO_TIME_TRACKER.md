# Robô "Lançar Time Tracker" — Power Automate para desktop

Este robô lê a fila de lançamentos gerada pelo Sistema de Comissionamento SCADA e preenche o
**Lançamento manual** do Time Tracker em cada Task do Azure DevOps, usando o **seu login** no navegador.
Ele não usa API, não precisa de licença paga e não altera nenhuma permissão: faz exatamente o que você
faria clicando na tela.

> Confirme com seu gestor que o uso de automação de tela (RPA) é aceito na sua área.

## Como as duas partes conversam

| Arquivo (na "Pasta do robô") | Quem escreve | Conteúdo |
|---|---|---|
| `fila_timetracker.csv` | Sistema | Um lançamento por linha: `id;task;url;chamado;data;inicio;fim;anotacoes` |
| `retorno_timetracker.csv` | Robô | Resultado de cada lançamento: `id;status;mensagem;datahora;print` |
| `prints\<arquivo>.png` | Robô | Captura da tela quando um lançamento falha |
| `Rodar_Robo_TimeTracker.bat` / `Agendar_Robo_TimeTracker.bat` | Sistema | Execução e agendamento no Windows |

Valores de `status` aceitos pelo sistema:

| status | Quando o robô grava | O que o sistema faz |
|---|---|---|
| `OK` | Salvou **e encontrou** o registro na lista da Task | Marca **Enviado** (conferido) |
| `JA_EXISTE` | Antes de lançar, achou um registro igual na Task | Marca **Enviado** sem lançar de novo |
| `NAO_CONFIRMADO` | Salvou, mas o registro não apareceu na lista | Marca **Falhou** e pede para conferir a Task antes de reenviar |
| `ERRO` | Falhou depois das novas tentativas | Marca **Falhou**, mostra a mensagem e o link **Ver print do erro** |
| `LOGIN` (id `*`) | O Azure DevOps pediu login ou MFA | Mantém tudo na fila e avisa para entrar e rodar de novo |

O separador é `;`, a codificação é UTF-8, a data vem no formato `dd/MM/yyyy` e os horários no formato `HH:mm`.
Trechos que passam da meia-noite já chegam divididos em dois lançamentos, um para cada dia. Pausas curtas
(padrão: menos de 5 min) já chegam agrupadas num único lançamento.

## O que o sistema já confere antes de a fila sair

Lançamentos com algum destes problemas ficam em vermelho e **não vão para a fila**:
- sem Task do Azure DevOps;
- mais de 10 h num único lançamento;
- horários que se sobrepõem a outro lançamento do mesmo dia (de qualquer chamado);
- data ou horário no futuro.

## Uso no dia a dia

1. **No Sistema:** Relatórios → Horas → Lançamentos no Time Tracker. Corrija o que estiver em vermelho.
2. Clique em **Enviar e rodar o robô**. A fila é gravada e o fluxo é aberto no Power Automate para desktop.
   - **Enviar selecionados** só grava a fila; **Rodar robô** só abre o fluxo.
3. Não é preciso clicar em **Ler retorno do robô**: enquanto houver itens na fila, o sistema confere o arquivo de
   retorno a cada 20 segundos e atualiza as situações sozinho.

### Automático no fim do dia (opcional)
Em **Configurações → Azure DevOps · Time Tracker e robô**:
1. Ligue **No horário do lembrete, colocar na fila os lançamentos pendentes sem problemas**. No horário do lembrete
   (padrão 17:30), com o sistema aberto, a fila é montada sozinha.
2. Escolha o horário do robô (padrão 17:35) e clique em **Gravar agendamento na pasta do robô**.
3. Na pasta do robô, dê dois cliques em `Agendar_Robo_TimeTracker.bat` **uma única vez**. Ele cria, só para o seu
   usuário e sem administrador, a tarefa "Robo Time Tracker - Comissionamento SCADA" no Agendador de Tarefas,
   de segunda a sexta. Para remover: `schtasks /delete /tn "Robo Time Tracker - Comissionamento SCADA" /f`.
4. No console do Power Automate para desktop: **Configurações → desligue "Exibir caixa de diálogo de confirmação ao
   invocar fluxos externamente"**, senão a execução agendada para numa confirmação.

O computador precisa estar ligado, logado e desbloqueado no horário. O endereço de execução usado é
`ms-powerautomate:/console/flow/run?workflowName=Lançar Time Tracker`; o nome do fluxo pode ser trocado nas
Configurações. Se a sua licença do Power Automate para desktop não permitir abrir fluxos por endereço, rode o fluxo
manualmente pelo console — o resto continua igual.

## Preparação (uma vez)

1. **No Sistema:** em Relatórios → Horas, clique em **Pasta do robô** e escolha uma pasta, por exemplo
   `Documentos\TimeTracker`. Anote o caminho completo. Crie dentro dela a subpasta `prints`.
2. **No Power Automate para desktop:** instale a extensão do Power Automate no **Microsoft Edge**, pelo menu
   *Ferramentas → Extensões do navegador → Microsoft Edge*.
   - Se a instalação for bloqueada, a extensão depende de liberação da TI.
3. **No Edge:** deixe-o aberto e logado no Azure DevOps.

## Montagem do fluxo "Lançar Time Tracker"

Crie um fluxo com exatamente esse nome (ou ajuste o nome nas Configurações do sistema) e adicione as ações abaixo,
nesta ordem. Os nomes estão como aparecem no painel **Ações**.

**1. Configurar variável**
- `PastaRobo` = o caminho completo da pasta escolhida no Sistema.
- `Ret` = `%PastaRobo%\retorno_timetracker.csv`

**2. Se o arquivo não existir** → `%Ret%`
- **Gravar texto no arquivo**: `%Ret%`, texto `id;status;mensagem;datahora;print`, UTF-8. **Fim**.
- Se você já usava a versão anterior do robô, apague o retorno antigo uma vez para começar com o cabeçalho novo.

**3. Ler texto do arquivo** → `%Ret%` · saída `RetornoTexto` (para não repetir o que já foi feito).

**4. Ler do arquivo CSV** → `%PastaRobo%\fila_timetracker.csv` · UTF-8 · separador personalizado `;` ·
"primeira linha contém nomes de colunas" ligado · saída `Fila`. **Se** `Fila.RowsCount` = 0 → **Parar fluxo**.

**5. Anexar ao Microsoft Edge em execução** (ou **Iniciar novo Microsoft Edge** com o seu perfil) · saída `Navegador`.

**6. Checagem de login (melhoria 4)**
1. **Ir para a página da Web** → `%Fila[0]['url']%`
2. **Aguardar** 5 s e **Obter detalhes da página da Web** → *Endereço da página da Web* · saída `UrlAtual`.
3. **Se** `UrlAtual` *contém* `login.microsoftonline.com` **ou** `UrlAtual` *não contém* `dev.azure.com`:
   - **Gravar texto no arquivo** (anexar): `*;LOGIN;O Azure DevOps pediu login;%CurrentDateTime%;`
   - **Exibir mensagem** "Entre no Azure DevOps no Edge e rode o robô de novo." (pule esta ação se o robô for agendado)
   - **Parar fluxo**. **Fim**.

**7. Para cada** `Item` em `Fila`

1. **Se** `RetornoTexto` *contém* `%Item['id']%;OK` **ou** `%Item['id']%;JA_EXISTE` → **Próximo loop** → **Fim**.
2. **Configurar variável** `Arquivo` = `%Item['id']%` e **Substituir texto** `|` por `_` · saída `NomePrint`.
3. **Configurar variável** `Tentativa` = 1 e `Feito` = Falso.
4. **Loop condicional**: enquanto `Feito` = Falso **e** `Tentativa` ≤ 3 *(melhoria 3: novas tentativas)*
   - Envolva as ações 4.1 a 4.12 com **Ao ocorrer erro no bloco** → *Continuar a execução do fluxo* →
     *Ir para o fim do bloco*, e dentro do erro: **Configurar variável** `Erro` = `%LastError.Message%`.
   1. **Ir para a página da Web** → `%Item['url']%`
   2. **Aguardar conteúdo da página da Web** (30 s): aba **Time Tracker**. **Clicar no link da página da Web**: aba.
   3. **Aguardar conteúdo da página da Web** (30 s): botão **LANÇAMENTO MANUAL** (Ctrl + clique no botão para
      capturar o seletor dentro do iframe).
   4. **Conferência antes de lançar (melhoria 2 — obrigatória):** **Extrair dados da página da Web** → tabela
      **Registros** (Data, Início, Fim) · saída `Antes`. Converta `%Item['data']%` para o texto da tabela
      (**Converter texto em data e hora** + **Converter data e hora em texto**, formato `d 'de' MMMM`) · saída
      `DataTabela`. **Para cada** `L` em `Antes`: **Se** `L['Início']` = `%Item['inicio']%` **e** `L['Fim']` =
      `%Item['fim']%` **e** `L['Data']` contém `%DataTabela%` (sem diferenciar maiúsculas):
      **Gravar texto no arquivo** (anexar) `%Item['id']%;JA_EXISTE;;%CurrentDateTime%;` → `Feito` = Verdadeiro →
      **Sair do loop**. Depois do Para cada: **Se** `Feito` = Verdadeiro → **Sair do loop**.
   5. **Pressionar botão na página da Web**: **LANÇAMENTO MANUAL**.
   6. **Preencher campo de texto na página da Web**: Data = `%Item['data']%`, Início = `%Item['inicio']%`,
      Fim = `%Item['fim']%`, Anotações = `%Item['anotacoes']%`. Se um campo com máscara não aceitar, use
      **Clicar no elemento** + **Enviar teclas**.
   7. **Pressionar botão na página da Web**: **SALVAR**.
   8. **Aguardar** 3 s.
   9. **Conferência depois de lançar (melhoria 1):** **Extrair dados da página da Web** → tabela **Registros** ·
      saída `Depois`. Configure `Achou` = Falso e repita a comparação do passo 4 em `Depois`, marcando
      `Achou` = Verdadeiro quando encontrar.
   10. **Se** `Achou` = Verdadeiro → **Gravar texto no arquivo** (anexar) `%Item['id']%;OK;;%CurrentDateTime%;`
       **Senão** → `%Item['id']%;NAO_CONFIRMADO;Registro não apareceu na lista;%CurrentDateTime%;`
   11. `Feito` = Verdadeiro.
   12. *(fim do bloco protegido)*
   - Depois do bloco: **Se** `Feito` = Falso → **Aumentar variável** `Tentativa` em 1 → **Aguardar** 5 s.
5. **Se** `Feito` = Falso (falhou nas 3 tentativas):
   - **Tirar captura de tela** (*Take screenshot*) → tela inteira → arquivo `%PastaRobo%\prints\%NomePrint%.png`
   - **Gravar texto no arquivo** (anexar) `%Item['id']%;ERRO;%Erro%;%CurrentDateTime%;%NomePrint%.png`

> **Atenção:** se a falha acontecer *depois* do SALVAR (passos 4.8 a 4.10), a próxima tentativa começa pela
> conferência do passo 4.4 — se o registro já estiver lá, grava `JA_EXISTE` em vez de lançar de novo.

**8. Exibir mensagem** (opcional, desligue no modo agendado) → "Lançamentos processados."

## Testes recomendados antes de usar de verdade

1. Envie **um** lançamento curto de uma Task de teste e rode o robô acompanhando a tela.
2. Rode o robô **de novo** sem mudar nada. Ele precisa pular o item, porque o id já está no retorno com `OK`.
3. Saia do Azure DevOps no Edge e rode o robô. O retorno precisa ganhar uma linha `LOGIN` e o sistema avisa.
4. Apague a linha do retorno e rode de novo. A conferência de duplicidade precisa gravar `JA_EXISTE`.
5. Force um erro, por exemplo uma Task inexistente. O retorno precisa registrar `ERRO` com o print, e o Sistema mostra **Ver print do erro**.

## Limitações conhecidas

- **Mudanças de tela:** o robô depende da aparência do Azure DevOps e do Time Tracker. Se a tela mudar, é preciso
  capturar os elementos de novo.
- **Computador:** precisa estar desbloqueado enquanto o robô roda, com cerca de 5 a 10 segundos por lançamento.
- **Agendamento:** é feito pelo Agendador de Tarefas do Windows (local), não pela nuvem. A execução agendada pela nuvem exige licença paga.
- **Tasks:** o robô não cria Tasks. A Task de cada chamado precisa existir no Azure DevOps.
