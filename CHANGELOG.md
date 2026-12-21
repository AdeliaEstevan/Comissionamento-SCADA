# Histórico de versões

## 2.47.1
- Login: animação do símbolo S (contorno desenhado, preenchimento, documento e check), brilho que percorre o S, luz que circula pelo contorno e flutuação suave. Desligada quando o computador pede redução de movimento.

## 2.47.0
- Tela de login (identidade SCADA) com autenticação real pelo Supabase Auth: e-mail e senha validados no servidor, sessão com renovação automática e encerramento ao fechar o navegador, "Lembrar meu usuário" (só o e-mail), recuperação de senha por e-mail com definição da nova senha na própria tela, logout no menu ⋮.
- O sistema só carrega depois de uma sessão válida. Chave service_role/secret é recusada na configuração do servidor.

## 2.46.0
- Nova logo oficial (símbolo S com documento) no cabeçalho e no ícone da aba do navegador.

## 2.45.0
- Redundâncias removidas: botão "Novo comissionamento" saiu das telas Comissionamentos e SharePoint (fica no Início e no Ctrl+K).
- Início sem os blocos de cartões "Recursos do sistema" e "Comissionamento", que repetiam o menu; as contagens ficam só no "Meu dia".

## 2.44.0
- Abas "Neste computador · SharePoint · Horas" em todas as categorias de Relatórios (Transmissão, Desenvolvimento, Correção e Ajuste e Atividades), como já havia em Comissionamentos. "Modelos" continua só em Comissionamentos.
- A aba SharePoint abre direto na pasta da categoria (Transmissao, Desenvolvimento, Correcao_Ajuste).

## 2.43.0
- Menu "Trabalho" renomeado para "Relatórios", com as categorias Comissionamentos, Transmissão, Desenvolvimento, Correção e Ajuste e Atividades.
- "Novo comissionamento" saiu do menu e fica só na tela inicial (e na busca Ctrl+K).
- Nova tela Relatórios › Atividades: consulta das demais atividades e demandas registradas como apontamentos de horas, com busca, período, total de horas e exclusão individual.

## 2.42.0
- Nova etapa "Encerramento" (APR Remota, perguntas 27 a 34) antes de "Revisão e emissão", com status próprio na barra de etapas. Aparece só quando o atendimento tem APR Remota.
- A Revisão mostra apenas um resumo do encerramento com "Editar"; os alertas "Ir" levam direto à pergunta pendente na nova etapa.
- Atalhos Alt+1…8 seguem a ordem da barra de etapas. "Voltar para Revisão e emissão" (Modelos de Encerramento) continua abrindo a Revisão.

## 2.41.0
- Revisão e emissão: os Alertas de validação, o contador de bloqueantes e o botão "Marcar como concluído" passam a ser recalculados automaticamente (validação real) a cada alteração na APR de encerramento, sem precisar clicar nos alertas. Revalidação também ao clicar em concluir.

## 2.40.0
- Nova barra superior: logo com divisória, menu com ícones (Início, Trabalho, Consulta, Rotina, Configurações), indicador "Conectado | SharePoint", busca em botão redondo e menu ⋮ com tema, avisos, atalhos e backup.

## 2.39.0
- Caderno de testes (religador) – catálogo v1.1 com 4 novas funções: 19 · 46 Desbalanço de Corrente e 20 · 27 Subtensão (bloquear/desbloquear, mesmo padrão do 51 Sequência Negativa); 21 · Supervisão da Bobina de Fechamento e 22 · Supervisão da Bobina de Abertura (alarme Atuado/Desatuado com a equipe de campo).
- Modelo Excel ampliado com as linhas 158–187. Relatórios já existentes mantêm o catálogo v1.0.

## 2.38.1
- Cabeçalho: removida a logo do Grupo Energisa; fica só a logo do sistema, liberando espaço na barra principal.

## 2.38.1
- Cabeçalho: removida a logo do Grupo Energisa; fica só a logo do sistema, liberando espaço na barra principal. Os PDFs mantêm a identificação da Energisa.

## 2.38.0
- Nova identidade: logo da prancheta de testes e nome "SCADA · Documentos e Relatórios" no cabeçalho, no ícone da aba, no título da janela e nas notificações. Os PDFs oficiais mantêm o cabeçalho da Energisa.

## 2.37.0
- Meu dia › APRs Remotas incompletas: nova coluna "Ação" com lixeira para excluir uma APR incompleta por vez, com confirmação.
- A exclusão usa o identificador único do registro (não o número do chamado), remove apenas os dados da APR e é gravada no banco local. Relatório, testes, PDFs, SharePoint e DevOps não são alterados; APRs concluídas não aparecem para exclusão.

## 2.36.0
- SCADA Copilot redesenhado como chat: menu lateral recolhível (Nova conversa, Histórico, Biblioteca de POPs, Ajuda), conversa ao centro com caixa de pergunta fixa e painel de referências à direita.
- Boas-vindas com 5 exemplos clicáveis; respostas organizadas com POP, revisão, seção, página e botão "Consultar POP"; prévia real da página do PDF.
- Perguntas de continuação usam o POP da resposta anterior ("e quanto tempo devo aguardar?", "onde encontro isso no POP?").
- Histórico local com título automático, destaque da conversa ativa e exclusão; copiar resposta; avaliação 👍/👎.
- Estados de carregamento, erro e sem documentos. O motor continua por busca nos POPs (não gera texto novo).

## 2.35.0
- **Conclusão do caderno de testes**: validação central (cadPend) usada pelo lote, pela marcação individual, pelos indicadores, pela etapa e pela mensagem de conclusão. "Caderno de testes completo" só aparece quando todos os itens têm status e todo "Não realizado" tem justificativa (espaços não contam). "Todos não realizados" informa quantas justificativas faltam e leva ao primeiro campo.
- **Observações**: campo largo em linha própria (textarea que cresce com o texto). Realizado: opcional e discreto (botão "+ Obs."). Não realizado: "Justificativa obrigatória", destacada enquanto vazia. Enter vai ao próximo item, Shift+Enter quebra linha. Texto preservado ao trocar o status.
- **Indicador ⚡ esclarecido**: é o histórico de falhas — "Não realizado em X de Y anteriores" (comissionamentos anteriores do mesmo tipo de equipamento em que o item foi avaliado); não conta no progresso. Corrigido o layout que espremia o campo de observação.
- **Indicadores padronizados**: por categoria e geral — concluídos, realizados, não realizados, "sem status" e "sem justificativa" separados; barra = itens concluídos; "Só pendentes" e "Próximo pendente" incluem justificativas faltando.

## 2.34.1
- Modelos de Encerramento: botão "Voltar para Revisão e emissão" quando o e-mail é aberto a partir de um relatório (e "Voltar para a atividade" / "Voltar para o caderno de transmissão" nos demais casos).
- E-mail de comissionamento: corrigidos os parênteses duplicados no resumo dos testes ("(… (116 realizados, 37 não realizados))").

## 2.34.0
- **Menu em grupos**: Início · Trabalho (Relatórios, Novo comissionamento, Caderno de Transmissão, Desenvolvimento, Correção e Ajuste) · Consulta (SCADA Copilot · POPs, Catálogo) · Rotina (Horas, Modelos de Encerramento, SharePoint) · Configurações. No celular, os grupos abrem dentro do menu lateral.
- **Caderno de Transmissão**: cabeçalho com só "Exportar planilha marcada" à vista; demais ações no menu "Mais ações".
- **Avisos**: no máximo 2 na tela ao mesmo tempo; novo sino no topo com a central de avisos da sessão.
- **Contraste** do contador no filtro ativo.

## 2.33.0
- **POPs no fluxo**: na APR, no caderno de testes e na Revisão aparecem os POPs vigentes relacionados ao equipamento e à etapa, com botão para abrir o PDF e atalho "Perguntar ao Copilot".
- **Aviso de revisão nova de POP**: ao atualizar a pasta, uma revisão nova é detectada e avisada no Início; "Ver o que mudou" compara as duas revisões por seção (trechos incluídos, removidos, seções novas e removidas).
- **Conferência agrupada por descrição** (transmissão): uma linha por descrição repetida, com confirmar, trocar ou N/A para todas as linhas do grupo de uma vez.
- **Duplicar para outro equipamento**: nova janela (Revisão e lista de relatórios) com novo código operativo, equipamento, documento e chamado; copia identificação, modelo, ajustes e a APR (sem o encerramento 27–34).

## 2.32.1
- Removida a janela "Iniciar comissionamento" (Distribuição/Transmissão): o novo comissionamento abre direto na APR, e o modelo (religador, regulador ou transmissão) é definido pelo tipo de equipamento escolhido na pergunta 12.

## 2.32.0
- **SCADA Copilot · POPs** dentro do sistema (offline): lê a pasta "Procedimentos SCADA" do SharePoint sincronizada pelo OneDrive (somente leitura), subpastas "POP - …" com PDF (prioridade) ou .docx.
- Código e revisão pelo nome do arquivo ou pela primeira página; a maior revisão vira **vigente automaticamente**, as anteriores ficam como histórico e nunca são usadas nas respostas.
- Motor de busca do SCADA Copilot reaproveitado (BM25 em português, dicionário de termos da operação, ponto-chave citado do texto, recusa quando o assunto não está nos POPs vigentes).
- Respostas com o trecho do POP, os passos da seção, os cuidados e as fontes com botão para abrir o PDF na página.
- Biblioteca de POPs com revisão vigente, data, páginas, revisões anteriores e avisos (PDF digitalizado, código não identificado).
- Índice guardado neste computador; "Atualizar" relê só arquivos novos ou alterados. Leitor de PDF (pdf.js) embutido, sem internet.

## 2.31.0
- Logo do Grupo Energisa em alta resolução (3840 px, redesenhado em vetor) no topo do sistema, nos PDFs e nas planilhas Excel.

## 2.30.3
- Alimentador (AL) opcional nos relatórios de Transmissão (área Transmissão ou equipamento de transmissão): não bloqueia a APR, a identificação nem a conclusão. Continua obrigatório nos religadores e reguladores.

## 2.30.2
- Revisão geral: e-mail de encerramento de relatórios de Transmissão usava o modelo de comissionamento em três pontos (Revisão, Ctrl+K e busca do chamado) — agora usa o modelo Transmissão com SE e resumo dos testes.
- Busca de chamado em Modelos de Encerramento reconhece cadernos de transmissão avulsos.
- Textos de conclusão no modelo Transmissão falam em "pontos sem resultado de teste" (antes "procedimentos").
- Dados temporários da associação deixam de ser gravados nos pontos (relatórios menores).

## 2.30.1
- Removido o painel "Indicadores do setor": esses dados já vêm do PraTica, onde os chamados são recebidos e fechados.

## 2.30.0
- **Fechar chamado em um clique** (Revisão): concluir, gerar PDF e Excel, publicar no SharePoint, enviar as horas do cronômetro ao robô do Time Tracker e abrir o e-mail de encerramento, com checklist de progresso e etapas opcionais.
- **Indicadores do setor** (Início): volume mensal, por empresa (com horas e % para rateio), por tipo de equipamento, tempo médio, % de testes não realizados, não finalizados no atendimento, maturidade das equipes e qualidade (APR 27/29/31), procedimentos que mais falham; filtros de período e empresa; exportação em Excel.
- **Histórico de falhas**: no caderno, procedimentos que falharam em ≥30% de pelo menos 3 comissionamentos anteriores do mesmo tipo recebem um selo com a taxa; aviso no topo do caderno. No caderno de transmissão, por cliente e ponto ADMS.
- **Checklist pré-campo** gerado do histórico (copiar texto ou PDF) para enviar à equipe de campo antes do teste.

## 2.29.0
- Novo modelo de relatório **Transmissão** dentro do comissionamento: a área "Transmissão" no Novo comissionamento foi liberada, e na Distribuição os equipamentos de transmissão escolhidos na APR (pergunta 12) também ativam esse modelo — como o Regulador de Tensão ativa o modelo RT.
- Etapas do modelo: Identificação, Lista de pontos do cliente, Associação ADMS, Caderno de testes, Eventos ADMS, APR Remota, Revisão e emissão.
- Eventos importados no caderno vão para os eventos do relatório e servem de evidência por ponto.
- Revisão adaptada (sem medições/ajustes); Excel = lista do cliente marcada; PDF = resumo dos testes; validação própria (lista importada, associações e pontos não testados).
- Configurações: card "Equipamentos de Transmissão" para escolher quais tipos da pergunta 12 usam o modelo.

## 2.28.0
- Caderno de Transmissão: importação dos eventos do ADMS (CSV/Excel) como evidência por ponto (associação pelo nome ADMS no campo Elemento, priorizando a SE do caderno); filtro "Com evento e sem resultado"; janela de eventos com marcação manual do resultado.
- Conferência em lote: ao confirmar ou associar um ponto, o sistema oferece aplicar a mesma associação às linhas com a mesma descrição em outros vãos.
- PDF do resumo (identificação, resumo por vão, não testados, N/A justificados, fora do escopo, pendentes) no padrão visual dos relatórios.
- Integração: modelo de e-mail de encerramento "Transmissão", botão Apontar horas com o chamado preenchido, Salvar no SharePoint em Transmissao/<SE>/<chamado> (planilha marcada, PDF e dados) e exibição na aba SharePoint.

## 2.27.0
- Novo módulo **Caderno de Transmissão**: importa a lista de pontos do cliente (.xlsx), detecta cabeçalhos e blocos (DI/DO), lê SE/código operativo/fabricante, associa cada ponto ao padrão ADMS (PADRAO_DIG_MED_1_2: 1.060 digitais, 269 medições, De-Para) com pontuação de confiança.
- Tela de conferência: sem correspondência, duvidosas, sugestão alta, confirmadas, não se aplica, possíveis duplicidades; troca manual pelo catálogo; N/A com justificativa.
- RESERVA e OFF (fora do escopo) viram N/A automaticamente.
- Base de correspondências aprendida por cliente (associações ambíguas nunca são reaproveitadas automaticamente).
- Testes por vão: TESTADO / NÃO TESTADO / N/A, com observação.
- Exporta a própria planilha do cliente com colunas RESULTADO, NOME ADMS, DESCRIÇÃO ADMS, ASSOCIAÇÃO, OBSERVAÇÃO e linhas pintadas (verde/vermelho/cinza) + aba RESUMO TESTES. Exportação bloqueada enquanto houver ponto sem associação.
- Conferência de linhas (nenhuma linha perdida); cadernos e base entram no backup.

## 2.26.1
- Desempenho: tela de Horas com muitos registros ficou ~7x mais rápida (2,2 s → 0,3 s): histórico mostra os 100 mais recentes, lançamentos já enviados ficam ocultos e a lista carrega por partes.

## 2.26.0 — Modelos de Encerramento
- Nova área "Modelos de Encerramento" (cartão no Início, Ctrl+K e botão "E-mail de encerramento" no relatório concluído e no Desenvolvimento/Correção finalizados).
- Categorias: Comissionamento (padrão atual com redação revisada), Desenvolvimento SCADA, Ajuste/Correção SCADA e Formulário de Correção e Ajuste (chamado resolvido conforme solicitado + PDF do formulário).
- Campos dinâmicos por categoria, preenchidos com os dados do registro; assunto e mensagem gerados, prévia editável, Copiar assunto / Copiar mensagem / Limpar campos.
- Anexos só são mencionados quando marcados; linhas com dados vazios são retiradas; destinatários lembrados por empresa.
- Textos dos modelos editáveis em Configurações. Nenhum e-mail é enviado pelo sistema.

## 2.25.0
- Ao informar Empresa e Código operativo (na APR ou na Identificação), o sistema localiza o comissionamento anterior do equipamento e oferece preencher, com um clique, os campos vazios: Subestação, Alimentador, Equipe de campo, Atividade/projeto, Identificação e Tipo de equipamento. Nada é sobrescrito; fica registrado no histórico.
- Autocompletar com valores já usados em SE, AL, Equipe de campo, Atividade/projeto, Identificação e Código operativo; grafias que diferem só em maiúsculas, acentos ou espaços são ajustadas para a já cadastrada.

## 2.24.1
- Identificação: relatórios criados antes do fluxo APR, mas com a APR respondida, também deixam de pedir chamado, empresa, equipe, código operativo, SE, AL, documento operativo e datas (mostrados no quadro da APR).
- Equipamento vem do código operacional e Atividade/projeto vem da pergunta 9 da APR quando estiverem vazios; quadro mostra também o tipo de equipamento (pergunta 12).

## 2.24.0
- Robô acha a Task sozinho: abre a User Story (pelo #ID da estrutura) e procura a Task cujo título é o número do chamado.
- Robô cria a Task quando não existe (filha da User Story, título = número do chamado), confere e devolve o ID ao sistema; opção nas Configurações.
- Retorno do robô com status TASK (encontrada/criada): o sistema preenche a Task e a lembra para o chamado.
- Ao iniciar o cronômetro de um chamado não classificado, o sistema pede Epic › Feature › User Story com sugestão (pode ser desligado).
- Lançamentos sem ID de Task deixam de ser bloqueados quando a User Story tem #ID.

## 2.23.2
- Campo Task no DevOps aceita o ID ou o link da Task (o ID é extraído do link).

## 2.23.1
- Relatórios salvos por versões antigas (sem algum campo) são completados ao abrir, sem alterar o que já existe — antes podiam travar a tela Início e a etapa Medições.

## 2.23.0 — hierarquia do Azure DevOps
- Estrutura Epic › Feature › User Story do backlog "SCADA Team" (editável em Configurações, com ID opcional de cada item).
- Horas: novo cartão "Apontar horas" (Epic → Feature → User Story → chamado/título → Task → data, início e fim), com atalhos dos recentes; vale também para atividades administrativas e internas (título livre).
- Comissionamentos, desenvolvimentos e correções são classificados na hierarquia (sugestão pelo tipo, produto e abrangência; o usuário confirma).
- A Task é lembrada por chamado + User Story e reaproveitada.
- Bloqueios: lançamento sem classificação não vai para a fila; o mesmo chamado não pode ficar em duas User Stories; User Stories de sistema exigem número de chamado.
- Fila do robô ganhou as colunas epic, feature, user_story e user_story_id (preparação para integração futura).
- Banco local atualizado para a versão 3 (nova área "apontamentos"); dados existentes preservados.

## 2.22.5
- Robô Python: funciona com Azure DevOps Server próprio (ex.: devops.energisa.com.br) — o endereço é lido do link da Task; aviso claro quando já existe uma janela do Edge do robô aberta; sem a faixa "--no-sandbox".

## 2.22.4
- Horas: "Pasta do robô" mostra a pasta atual e permite escolher outra.

## 2.22.3
- Inicialização protegida: se outra aba com versão antiga estiver usando o banco local, ou alguma etapa travar, o sistema mostra o motivo em vez de ficar carregando para sempre.

## 2.22.2
- Fila do robô: se a pasta não estiver escolhida/autorizada, os lançamentos voltam para "pendente" (antes ficavam "na fila" sem arquivo gravado).
- Horas: o botão "Pasta do robô" mostra o nome da pasta escolhida.
- Robô Python: perfil do Edge fora da pasta do robô/OneDrive (C:\Users\<você>\RoboTimeTracker); detecção de login mais segura; não relança automaticamente itens "não confirmados" (evita lançamento em dobro); aceita avisos "sair da página"; mostra a pasta usada.

## 2.22.1
- Robô Python: Descobrir_Campos funciona sem fila (pede o link da Task); mensagem de fila vazia mostra em qual pasta o robô procurou.

## 2.22.0
- Robô do Time Tracker em Python + Playwright (robo/robo_timetracker.py), alternativa ao Power Automate: usa o Edge instalado com o login do usuário, confere antes e depois de lançar, novas tentativas, print do erro e aviso de login; mesmo formato de fila e retorno.
- Configurações: escolha do robô (Power Automate ou Python); o botão grava na pasta do robô o script, Instalar_Playwright.bat, Rodar_Robo_TimeTracker.bat, Descobrir_Campos.bat e o agendamento.

## 2.21.0
- Eventos ADMS: botão "Importar planilha" (CSV ou Excel .xlsx do Sumário de Eventos), também por arrastar e soltar.
- Ignora a linha "sep=;" do Excel e sempre a primeira linha (cabeçalho); importa a partir da 2ª linha, preservando valores e ordem das colunas; linhas vazias são desconsideradas.
- Conferência dos eventos antes de gravar, com opção de acrescentar (sem repetir eventos iguais) ou substituir; mensagem com a quantidade importada e opção de desfazer.

## 2.20.0
- APR Remota: perguntas 27 a 34 (encerramento do atendimento) saíram da etapa APR e passaram para a etapa Revisão, logo acima da Finalização.
- A APR passa a contar como completa com as perguntas 1 a 26 (status da etapa e "APRs incompletas" do Meu dia).
- O encerramento (27, 29 a 34) é obrigatório para concluir o relatório; o esforço (28) continua preenchido pelo cronômetro ao concluir.
- PDF da APR, Excel e cópia para o Forms seguem com as 34 perguntas na ordem original.

## 2.19.0 — robô do Time Tracker
- Retorno do robô com novos status: OK (conferido na lista da Task), JA_EXISTE, NAO_CONFIRMADO, ERRO com print e LOGIN.
- Falhas mostram "Ver print do erro" (pasta prints do robô); itens não confirmados não vêm marcados para reenvio.
- Validação antes da fila: sem Task, mais de 10 h, sobreposição de horários e data futura bloqueiam o envio.
- Agrupamento de trechos com pausa curta (padrão 5 min) e anotação padrão configurável.
- Botões "Rodar robô" e "Enviar e rodar o robô" (abre o fluxo pelo endereço ms-powerautomate).
- Leitura automática do retorno a cada 20 s enquanto houver itens na fila.
- Fila automática no horário do lembrete (opcional) e arquivos .bat para agendar o robô no Agendador de Tarefas.
- Guia do robô (docs/ROBO_TIME_TRACKER.md) atualizado com checagem de login, conferência antes e depois, novas tentativas e print.

## 2.18.0
- Rascunhos vazios (sem chamado, sem APR e sem dados técnicos) são descartados ao sair deles e na abertura do sistema.
- Aba SharePoint: árvore de pastas (Comissionamentos, Desenvolvimento, Correção e Ajuste, Backups) com contagem, filtro por pasta/empresa, pesquisa, abrir e baixar arquivos.
- Desenvolvimento passa a ser publicado em Desenvolvimento / EMPRESA / chamado (empresa perguntada na primeira publicação). Pastas das empresas criadas automaticamente nas três raízes.
- APR: oferece copiar respostas da última APR do mesmo tipo de equipamento (SIM/NÃO, observações, abrangência, produto, equipe, pré-testes, tipo de atividade, meio de comunicação). Só preenche campos vazios.
- Frases prontas nas observações (APR, desvios, observações do comissionamento e do desenvolvimento), com opção de salvar novas frases.
- Aviso quando o número do chamado já existe em outro relatório ou atividade.
- Lembrete diário de lançamentos pendentes no Time Tracker (padrão 17:30, configurável).
- Backup automático diário em Backups / usuário na pasta do SharePoint (últimos 30 dias), com restauração pela aba SharePoint.

## 2.17.0
- "Meu dia" visual: anel de progresso da meta diária de 8 h, com estados contando/pausado/parado e botões Pausar, Retomar e Finalizar.
- Linha do tempo de hoje com blocos coloridos por tipo de atividade e marcador "agora"; clique abre o chamado.
- Indicadores com ícone, cor de status e contagem animada; clique rola até a lista.
- Animações desativadas com movimento reduzido.

## 2.16.0
- Animação da tela Início alterna entre Religador, Regulador de Tensão, Desenvolvimento e Correção/Ajuste.
- Saída SharePoint incluída no diagrama; subtítulo atualizado para todos os módulos.
- Com movimento reduzido ativado, a animação fica parada no primeiro equipamento.

## 2.15.1 · 06/12/2026
- "Meu dia" saiu do menu principal e passou a ficar na tela Início, logo abaixo de Recursos do sistema. Substitui a lista "Continuar preenchimento", que repetia os rascunhos.
- Em "Meu dia", só aparecem as listas que têm itens; sem pendências, ficam o resumo e o cronômetro.

## 2.15.0 · 06/12/2026
- **Meu dia** (novo item no menu): reúne o cronômetro ativo, o tempo cronometrado hoje, APRs incompletas, comissionamentos em andamento, registros de Desenvolvimento e Correção/Ajuste não finalizados, lançamentos pendentes no Time Tracker e concluídos ainda não publicados no SharePoint (com "Publicar todos"). Cada item abre direto o registro.
- **Desenvolvimento e Correção/Ajuste no SharePoint**, na mesma pasta vinculada do comissionamento:
  - `Desenvolvimento/<chamado>/Desenvolvimento_<chamado>.pdf` e `.json`
  - `Correcao_Ajuste/<EMPRESA>/<chamado>/Correcao_Ajuste_<chamado>.pdf` e `.json`
  Publicados automaticamente ao finalizar (quando a pasta está vinculada) ou pelo botão "Publicar no SharePoint". Outro registro do mesmo chamado nunca é sobrescrito sem confirmação.
- PDF dos registros de Desenvolvimento e Correção/Ajuste, com a identidade visual dos relatórios.
- Correção: o aviso de cronômetro já ativo aparecia repetido na tela de Desenvolvimento/Correção.

## 2.14.0 · 06/12/2026
- **Cronômetro automático**: começa sozinho quando o número do chamado é informado na APR Remota (comissionamento) ou no formulário de Desenvolvimento SCADA. Não inicia sem chamado nem quando outro chamado está com o cronômetro ativo (avisa).
- **Esforço preenchido na conclusão**: ao concluir o relatório, o cronômetro é finalizado e a pergunta 28 da APR (Esforço) recebe o tempo em HH:MM:SS; ao finalizar o registro de Desenvolvimento, o mesmo acontece com a pergunta 16 (Esforços). Valores digitados à mão são mantidos (o sistema avisa a diferença).
- O cronômetro passa a valer também para os registros de Desenvolvimento e Correção/Ajuste: aparece no topo, sobrevive à atualização da página, entra no histórico de horas e pode ir para o Time Tracker.
- Configurações: opção para ligar/desligar o início automático do cronômetro (ligada por padrão).

## 2.13.2 · 06/12/2026
- Início sem botões duplicados para novo comissionamento: ficou só "Iniciar comissionamento". O card do módulo "Comissionamento" passa a abrir a lista de relatórios, como os módulos de Desenvolvimento e Correção/Ajuste abrem as suas listas. O card "Novo comissionamento" da seção Comissionamento foi retirado.

## 2.13.1 · 06/12/2026
- Desenvolvimento SCADA, pergunta 3 (Tipo de desenvolvimento): lista fechada com as 32 opções do Forms, de "Disjuntor de Linha" a "Nobreak". Valores digitados antes continuam visíveis e aparecem como pendência até a escolha de uma opção da lista.

## 2.13.0 · 06/12/2026
- **Recursos do sistema** reorganizado em três módulos: Comissionamento, Desenvolvimento SCADA e Correção e Ajuste SCADA, cada um com acesso, formulário e histórico próprios.
- **Desenvolvimento SCADA**: formulário "Validação Atividade de desenvolvimento ADMS" (17 perguntas, mesma numeração, textos e opções do Forms; seleção múltipla nas perguntas 7, 9, 10, 11 e 12, com limite de 9 na pergunta 7; "Outra" com especificação; validação de datas e do esforço HH:MM:SS).
- **Correção e Ajuste SCADA**: "Formulário de correção/ajuste" completo (classificação, ações, telas, pontos, equipamentos, objetos visuais, etapas, validações técnicas e classificação complementar; quantidades 0/1/2/3/Outra com número).
- Fabricante na correção/ajuste: apenas **ADMS** e **ELIPSE POWER** para novos registros. Registros antigos com SIEMENS P5 são preservados, aparecem como "histórico", ficam fora dos indicadores e precisam ser reclassificados apenas se forem reabertos e finalizados de novo.
- Salvamento automático, finalizar com confirmação, reabrir para edição com registro no histórico, excluir rascunho, "Copiar respostas para o Forms".
- Listas com indicadores e filtros por chamado, tipo/ação, empresa, sistema, situação e período. Busca (Ctrl+K) e backup incluem os novos registros.
- Armazenamento: novo espaço "atividades" no mesmo banco local (versão 2), sem alterar os relatórios existentes.

## 2.12.0 · 05/12/2026
- **Nova tela inicial: Distribuição / Transmissão.** "Iniciar comissionamento" e "Novo comissionamento" mostram as duas áreas no lugar do antigo card de tipo de equipamento.
- **Distribuição:** começa pela APR Remota, como antes. A pergunta 12 da APR (Tipo de equipamento a ser comissionado) define o modelo do relatório: "Regulador de Tensão" carrega o modelo RT existente (verificações, medições RG1–RG3/TAP, caderno RT-1.0); os demais tipos usam o modelo Religador/Disjuntor existente. As etapas do relatório só abrem depois da identificação e do tipo de equipamento.
- Trocar o tipo de equipamento depois de preencher medições, caderno ou ajustes pede confirmação antes de descartar esses dados; identificação, APR, eventos e cronômetro são mantidos. A troca fica registrada no histórico.
- **Transmissão:** aparece na tela inicial com a indicação "Em breve" e ainda não cria relatórios.
- Relatórios já existentes, modelos, Excel, PDF, SharePoint e controle de horas sem alteração.

## 2.11.2 · 05/12/2026
- APR Remota: removido o "*" depois das perguntas.
- Identificação: o Responsável vem do "Responsável padrão neste computador" (Configurações) e não é mais pedido no formulário. O nome aparece no topo da etapa. Sem responsável cadastrado, o sistema avisa e mostra o campo para preenchimento.

## 2.11.1 · 03/12/2026
- APR Remota com o mesmo layout do Microsoft Forms: uma pergunta embaixo da outra, na ordem 1 a 34. A pergunta 7 fica sempre visível, obrigatória apenas para equipe terceirizada. Os textos de ajuda são os do Forms.
- Documento operativo, Número do chamado e Código operacional passam a ser obrigatórios: sem eles não se avança da APR e o relatório não pode ser concluído (também nos relatórios antigos).
- Lista de pendências da APR em ordem numérica.

## 2.11.0 · 01/12/2026
- **Lançamentos no Time Tracker (Azure DevOps)** em Relatórios → Horas. Cada trecho do cronômetro (iniciar/retomar até pausar/finalizar) vira um lançamento com Data, Início, Fim e Anotações, igual ao "Lançamento manual" do Time Tracker. Trechos que passam da meia-noite são divididos por dia.
- Task do Azure DevOps por chamado, com link direto para abrir a Task.
- Ajuste manual de data, horários e anotações antes de enviar; opção "Não enviar" para descartar um trecho; "Copiar" para lançar à mão.
- Envio ao robô: o sistema grava `fila_timetracker.csv` numa pasta escolhida; o robô do Power Automate para desktop preenche o Time Tracker com o login do usuário e grava `retorno_timetracker.csv`. O sistema lê o retorno e marca cada lançamento como Enviado ou Falhou, sem duplicar.
- Configurações: endereço do projeto no Azure DevOps (padrão `https://dev.azure.com/Energisa/SCADA`).
- Guia de montagem do robô em `docs/ROBO_TIME_TRACKER.md`.

## 2.10.4 · 30/11/2026
- APR Remota: todas as perguntas de seleção usam o mesmo tipo de lista suspensa (padrão da pergunta 12). As perguntas 27 (Atividade finalizada: Sim/Não) e 31 (Ajuste no equipamento) deixaram de ser campos de texto com sugestões.

## 2.10.3 · 30/11/2026
- APR Remota, pergunta 9 (Tipo de atividade/projeto): lista fechada com Equipamento novo, Retrofit, Preventiva, Corretiva, Teste com equipe de campo e TAF.
- APR Remota, pergunta 12 (Tipo de equipamento a ser comissionado): lista fechada com os 32 tipos do Forms, na mesma ordem. Nos relatórios de Regulador, botão "Usar Regulador de Tensão".

## 2.10.2 · 30/11/2026
- APR Remota, pergunta 4 (Produto / Fabricante): lista fechada com as opções do Forms: Elipse Power, Siemens P5, ADMS e SCATEX.

## 2.10.1 · 30/11/2026
- APR Remota, pergunta 3 (Abrangência): lista fechada com as opções do Forms: GERAÇÃO DISTRIBUIDA, TRANSMISSORA e DISTRIBUIDORA. Valores digitados antes continuam visíveis e aparecem como pendência até que uma opção da lista seja escolhida.

## 2.10.0 · 30/11/2026
- **Responsável padrão neste computador** (Configurações): preenche o campo Responsável dos novos relatórios e o registro de horas do cronômetro. Continua editável em cada relatório. Botão para preencher os rascunhos que estão sem responsável.
- **Cronômetro sincronizado entre abas**: iniciar, pausar, retomar e finalizar em uma aba aparece nas outras na hora, sem atualizar. Antes de iniciar, o sistema confere o armazenamento para garantir um único cronômetro ativo, mesmo com várias abas abertas.
- O salvamento automático de uma aba não apaga mais o cronômetro gravado por outra aba (preserva também o histórico de alterações).
- Ao voltar para uma aba que estava em segundo plano, o cronômetro é conferido de novo.

## 2.9.0 · 30/11/2026
- **Cronômetro por chamado** no canto superior direito do cabeçalho, visível em todas as telas: Iniciar, Pausar, Retomar e Finalizar (com confirmação). Mostra o número do chamado e o tempo em HH:MM:SS, com indicador verde (contando) ou amarelo (pausado).
- Usa o número do chamado da APR Remota/Identificação; não inicia sem chamado; só um cronômetro ativo por vez; um registro de tempo por chamado.
- Tempo calculado a partir dos horários de início, pausa, retomada e fim gravados no próprio relatório (IndexedDB). Sobrevive a atualização da página e ao fechamento do navegador; períodos pausados não contam.
- Finalizar consolida o tempo total e bloqueia alterações e reinícios.
- **Relatórios → Horas**: histórico com chamado, empresa, equipamento, responsável, data, início, finalização e tempo total. Filtros por chamado, empresa e período, total geral, "Copiar para o DevOps" e exportação CSV.
- Revisão mostra o tempo dedicado (ex.: 02h30min) com "Copiar para o DevOps". A pergunta 28 da APR pode usar o tempo do cronômetro.
- Aviso informativo ao sair de um chamado com o cronômetro contando (a navegação não é bloqueada).

## 2.8.0 · 30/11/2026
- **PDF APR Remota + Relatório de Comissionamento**: quando a APR está preenchida, o PDF do relatório começa pela APR (Parte 1) e segue com o relatório, num único arquivo.
- **PDF só da APR Remota** (`APR_Remota_<chamado>.pdf`): botões na etapa APR, na Revisão, no aviso de conclusão e na busca (Ctrl+K).
- SharePoint: além de `Relatorio_<chamado>.pdf` (APR + relatório), `Dados_<chamado>.xlsx` e `Dados_<chamado>.json`, publica `APR_Remota_<chamado>.pdf` quando há APR.

## 2.7.0 · 30/11/2026
- **Fluxo integrado APR Remota → Relatório**: todo novo comissionamento começa pela APR Remota (etapa 1). As demais etapas só abrem depois de preenchida a identificação da APR.
- Identificação gravada uma única vez no relatório (`r.d`): chamado, empresa, equipe de campo, código operacional, subestação, alimentador, documento operativo e datas. A etapa Identificação mostra esses dados em modo consulta, com o botão "Corrigir na APR".
- **Número do equipamento vinculado ao código operacional da APR**: preenchido automaticamente e atualizado quando o código é corrigido na origem.
- **Prevenção de sobrescrita**: se o Equipamento tiver um valor manual diferente do código da APR, o sistema não altera nada e pede uma decisão (usar o da APR ou manter). A decisão fica no histórico e a divergência aparece nos alertas da revisão.
- O relatório reabre na última etapa usada.
- Pergunta 1 da APR avisa quando o número do chamado não é só numérico, como exige o Forms.
- Pergunta 12 sugere o tipo de equipamento conforme o modelo do relatório.
- Relatórios anteriores continuam com a Identificação editável como antes.

## 2.6.0 · 30/11/2026
- **APR Remota** no sistema: nova etapa "APR Remota" (antes da Revisão), nos modelos Religador e Regulador de Tensão, com as 35 perguntas do formulário oficial do Time SCADA.
- Os dados de identificação (chamado, empresa, equipe, datas, código, SE, alimentador e documento operativo) são os mesmos da etapa 1, sem redigitar.
- Blocos SIM/NÃO com botão "Todos SIM" (exceto "Do geral"), observações por bloco, classificação de 1 a 5 e alerta quando há impedimento para executar a atividade.
- Botão "Copiar respostas para o Forms": copia as respostas numeradas para lançar no Microsoft Forms. O sistema não envia nada ao Forms.
- A APR sai no PDF (seção final) e no Excel (aba "APR Remota") quando preenchida.
- Correção: botões SIM/NÃO selecionados agora aparecem destacados no tema escuro.

## 2.5.0 · 26/11/2026
- **Novo modelo: Regulador de Tensão (RT)**, independente do Religador. Ao criar um relatório, escolhe-se Religador/Disjuntor ou Regulador de Tensão.
- Etapas próprias do RT: Identificação · Verificações e endereço (check list inicial, navegabilidade ida/volta, endereço de instalação e observações) · Medições SCADA/Relé por RG1–RG3 e TAP 1–3 · Caderno de testes (48 itens, catálogo RT-1.0) · Eventos ADMS · Revisão e emissão.
- Excel do RT gerado sobre o modelo original (abas INICIO, CADERNO DE TESTE e Eventos) e PDF próprio com as seções A a H, com o nome da distribuidora conforme a Empresa.
- Caderno do RT transcrito do original com correção ortográfica (Prioridade, Alarmado, Regional, símbolo); o conteúdo técnico foi mantido.
- Medições de tensão com unidade padrão **kV** (Religador e Regulador); digitar "20,5 kV" separa número e unidade sem alterar o valor.
- Colagem de eventos aceita a linha `sep=;` exportada pelo ADMS.
- O Religador continua igual; relatórios existentes não foram alterados.

## 2.4.0 · 25/11/2026
- **Comparação com o comissionamento anterior do mesmo equipamento** (Empresa + Código operativo), buscando nos relatórios concluídos deste computador e na pasta do SharePoint.
- Ajustes de proteção mostram o valor anterior em cada campo; valores diferentes ficam destacados e geram aviso na revisão.
- Botão "Copiar ajustes do comissionamento anterior" (só com ação do usuário, registrado no histórico).
- Alerta quando o contador de operações é menor que o do comissionamento anterior.
- PDF sem página de capa: o relatório começa direto na Identificação.

## 2.3.0 · 24/11/2026
- Campo **Empresa** obrigatório (EAC, EPB, EMR, ESS, ESE, ETO, EMS, EMT, ERO).
- Publicação no SharePoint organizada em `Comissionamentos / EMPRESA / nº do chamado`, com `Relatorio_<chamado>.pdf`, `Dados_<chamado>.xlsx` e `Dados_<chamado>.json`.
- Bloqueio de sobrescrita quando outro relatório já ocupa a pasta do mesmo chamado.
- Versão do sistema visível em Configurações, nos atalhos e nos rodapés do PDF e do Excel.

## 2.2.0 · 24/11/2026
- Publicação automática no SharePoint (pasta sincronizada pelo OneDrive) ao concluir o relatório.
- Aba **No SharePoint** para consultar e reabrir relatórios publicados pela equipe.

## 2.0.0 · 24/11/2026
- Novo layout com navegação horizontal e tema escuro como padrão.
- Animação do fluxo de comissionamento na tela inicial.
- Logo oficial em alta resolução.

## 1.3.0 · 21/11/2026
- Busca universal (Ctrl + K), modo escuro, telas de conclusão, ilustrações e PDF com capa e sumário.

## 1.0.0 · 21/11/2026
- Primeira versão: identificação, medições, ajustes de proteção, caderno de testes (153 itens), eventos ADMS com colagem, revisão, exportação para Excel (modelo original) e PDF.
