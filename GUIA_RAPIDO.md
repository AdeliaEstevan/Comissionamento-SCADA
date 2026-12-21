# Guia rápido · Sistema de Comissionamento SCADA

Versão 2.3.0 · Equipe SCADA · GEAT · Energisa Paraíba

## O que é e como abrir

O sistema substitui o preenchimento manual da planilha de comissionamento: você registra as informações e ele gera o PDF e o Excel no modelo da equipe.

- Abra sempre no **Microsoft Edge** ou no **Google Chrome**. Outros navegadores não gravam na pasta do SharePoint.
- Abra sempre **pelo mesmo endereço**. Os rascunhos ficam guardados no navegador, e um endereço diferente não enxerga esses rascunhos.
- A versão do sistema aparece em **Configurações** e no rodapé de cada PDF. Informe-a ao relatar qualquer problema.

## Configuração inicial (uma vez por computador)

Vincule a pasta do SharePoint antes do primeiro relatório. Sem ela, nada é publicado automaticamente.

1. No SharePoint, abra a biblioteca da equipe e clique em **Sincronizar** (ou **Adicionar atalho a Meus arquivos**). A pasta passa a aparecer no Explorador de Arquivos, normalmente em *Energisa* ou *OneDrive - Energisa*.
2. No sistema, vá em **Configurações › Pasta do SharePoint › Vincular pasta** e escolha essa pasta.
3. Clique em **Permitir** quando o navegador pedir acesso de edição. Se aparecer "permitir em todas as visitas", aceite.
4. Clique em **Testar gravação**. A mensagem "Gravação na pasta funcionando" confirma a configuração.

O sistema cria sozinho a pasta `Comissionamentos` com as subpastas das empresas: EAC, EPB, EMR, ESS, ESE, ETO, EMS, EMT e ERO. Se o indicador no topo ficar amarelo ("Autorizar SharePoint"), clique nele e permita o acesso de novo.

## Fluxo do relatório em 6 etapas

Clique em **Iniciar comissionamento**. Tudo é salvo automaticamente, e você pode trocar de etapa a qualquer momento, inclusive pelos atalhos **Alt + 1 a 6**.

1. **Identificação:** os campos com * são obrigatórios para concluir, entre eles **Empresa**, que define a pasta de destino no SharePoint, e **Número do chamado**. Enter avança para o campo seguinte.
2. **Medições elétricas:** digite os valores do SCADA e do relé (vírgula ou ponto). Uma diferença maior que o arredondamento fica em vermelho e exige observação.
3. **Ajustes de proteção:** fase, neutro e SEF dos grupos A a F e o endereço de instalação.
4. **Caderno de testes:** marque cada item como **Realizado** ou **Não realizado** (teclas R e N). Um item não realizado exige observação. Os botões "Todos realizados" e "Todos não realizados" marcam uma ação inteira de uma vez.
5. **Eventos ADMS:** no Sumário de Eventos, selecione as linhas, copie (Ctrl+C) e cole aqui (Ctrl+V). Ctrl+Enter cria um evento novo e Ctrl+D duplica a linha.
6. **Revisão e emissão:** confira os alertas. Os vermelhos impedem a conclusão; os amarelos são só avisos. Depois, clique em **Marcar como concluído**.

## Conclusão e publicação no SharePoint

Ao concluir, o sistema grava sozinho três arquivos na pasta da empresa e do chamado. Não é preciso organizar nada manualmente.

```
Comissionamentos/EPB/234567/
├── Relatorio_234567.pdf
├── Dados_234567.xlsx
└── Dados_234567.json
```

- O **.json** guarda os dados do relatório. Com ele, qualquer colega reabre o relatório pela aba **Relatórios › No SharePoint**, edita e publica de novo.
- Rascunhos **não** vão ao SharePoint; só relatórios concluídos.
- Para reenviar, use **Enviar ao SharePoint** na etapa 6 ou o ícone de nuvem na lista de relatórios. Os arquivos são atualizados no lugar, sem cópias, e o SharePoint guarda as versões anteriores.
- Se já existir **outro relatório com o mesmo chamado e a mesma empresa**, o sistema bloqueia o envio e mostra o que está na pasta. Confira o número do chamado e a empresa antes de substituir.
- Para corrigir um relatório concluído, use **Reabrir para edição** e conclua de novo.

## Atalhos de teclado

| Atalho | Onde | Faz |
| --- | --- | --- |
| Ctrl + K | Qualquer tela | Busca universal: chamado, SE, número de item (ex.: 2.5), etapas e ações |
| Alt + 1 a 6 | Relatório aberto | Vai para a etapa |
| Enter / Shift + Enter | Campos e tabelas | Próximo / anterior campo na coluna |
| R · N · P | Caderno | Realizado · Não realizado · Pendente |
| O | Caderno | Escreve a observação do item |
| G | Caderno | Vai ao próximo item pendente |
| Ctrl + V | Eventos ADMS | Cola as linhas copiadas do ADMS |
| Ctrl + Enter · Ctrl + D | Eventos ADMS | Novo evento · Duplica a linha |
| ? | Qualquer tela | Mostra a lista de atalhos |

## Cuidados e dúvidas frequentes

- **Rascunhos ficam só neste computador.** Não limpe os dados do navegador enquanto houver relatório em andamento. Exporte um backup em **Configurações › Exportar backup completo** com frequência.
- **Trocou de computador?** Abra o relatório pela aba **No SharePoint** (só os concluídos) ou importe o backup exportado.
- **O indicador do topo ficou amarelo?** Clique nele e permita o acesso à pasta de novo.
- **O envio foi bloqueado por chamado duplicado?** Confira o número do chamado e a empresa na Identificação. Só substitua se tiver certeza de que o relatório que está na pasta é o errado.
- **O sistema não altera valores.** Medições, testes e eventos ficam exatamente como foram digitados; os alertas apenas orientam.
- **Problema ou sugestão?** Informe a versão (em Configurações) e, se possível, envie o arquivo .json do relatório.
