# Dashboard de Apontamento de Produtos

**Demonstração:** Dashboard Python/Dash local com planilha sintética.

**Validações:** [GitHub Actions](https://github.com/pedrodenadai29/dashboard-apontamento-producao/actions)

Aplicação local em Python/Dash para acompanhar a movimentação de produtos entre etapas de produção, visualizar indicadores do fluxo e manter um histórico das transferências. Os dados publicados são sintéticos.

## Demonstração visual

![Prévia real da aplicação](docs/demo-preview.jpg)

Dashboard executado localmente com nove produtos fictícios (DEMO-001 a DEMO-009). Os indicadores representam apenas essa simulação.

## Funcionalidades

- Visualização dos produtos agrupados por setor e pesquisa textual.
- Movimentação manual de cada produto para a próxima etapa.
- Indicadores de total de produtos, itens em andamento, finalizados e percentual de progresso.
- Registro das movimentações com produto, origem, destino e data/hora.
- Ação **ATUALIZAR** para exportar o estado atual para Excel.
- Ação **REINICIAR** para recarregar a distribuição da planilha inicial.

## Fluxo produtivo configurado

A versão atual trabalha com cinco etapas fixas, nesta ordem:

1. SETOR MONTAGEM DE BASE
2. SETOR DE PINTURA
3. SETOR ACABAMENTO FINAL
4. SETOR DE EXPEDIÇÃO
5. PRODUTO LIBERADO

Ao clicar no botão de um produto, o sistema registra a movimentação para a etapa seguinte. Os nomes dos setores e a sequência estão definidos no script.

## Entrada de dados

A planilha inicial `.xlsx` é lida sem cabeçalho:

- Primeira coluna: nome do setor.
- Colunas seguintes: códigos ou identificadores dos produtos presentes naquele setor.
- Os nomes dos setores devem corresponder aos cinco nomes configurados.
- Códigos com zeros à esquerda devem ser armazenados como texto no Excel; converter para texto após a leitura não recupera zeros já perdidos.

O exemplo [apontamento-inicial.xlsx](apontamento-inicial.xlsx) é utilizado por padrão.

## Requisitos e execução

Requisitos: Python 3.8 ou superior, Dash, Dash Bootstrap Components, Pandas e OpenPyXL.

Abra um terminal na pasta do projeto e execute:

~~~bash
python -m pip install -r requirements.txt
python APONTAMENTO-DE-PRODUTOS.py
~~~

Acesse o endereço informado no terminal (por padrão, `http://127.0.0.1:8050`). A interface utiliza Bootstrap e Font Awesome externos; a conexão com a internet é necessária para carregar esses recursos visuais.

### Configuração dos caminhos

| Variável de ambiente | Finalidade | Padrão |
| --- | --- | --- |
| `APONTAMENTO_ARQUIVO_INICIAL` | Planilha de entrada | `apontamento-inicial.xlsx` na pasta do script |
| `APONTAMENTO_DIRETORIO` | Pasta de saída | `dados/` na pasta do script |

Configure essas variáveis antes de iniciar o programa caso queira utilizar outras pastas ou planilhas. Não é necessário editar as constantes do script para essa finalidade.

## Arquivos de saída

| Arquivo gerado | Finalidade |
| --- | --- |
| `historico_movimentacoes.xlsx` | Histórico acumulado com as colunas `Produto`, `Origem`, `Destino` e `DataHora`. |
| `apontamento_final.xlsx` | Distribuição atual dos produtos por setor, exportada pela ação **ATUALIZAR**. |

Os arquivos de exemplo versionados usam hífens: [historico-movimentacoes.xlsx](historico-movimentacoes.xlsx) e [apontamento-final.xlsx](apontamento-final.xlsx). Os arquivos gerados durante a execução usam sublinhados e são gravados na pasta de saída configurada.

## Arquitetura e limitações

- Aplicação Dash local, com estado mantido durante a execução.
- Persistência em arquivos Excel locais, sem banco de dados integrado.
- Não há autenticação, controle de acesso por setor ou sincronização automática com TOTVS, SAP ou APS nesta versão.
- O fluxo segue a sequência fixa de setores; não é um editor livre de rotas.
- O modo de depuração fica desativado por padrão. Para desenvolvimento local, defina `APONTAMENTO_DEBUG=1` antes de iniciar. Não exponha o servidor diretamente à rede sem implementar controles de segurança e acesso.

## Dados e publicação — 13/12/2026

Os arquivos de entrada incluídos nesta versão contêm somente exemplos sintéticos. Imagens, PDFs e planilhas operacionais anteriores foram retirados da árvore atual. Relatórios podem ser gerados localmente com os exemplos. Dados reais devem ficar em pasta local fora do Git. A remoção da versão atual **não remove cópias dos commits antigos**; a auditoria de histórico registra essa pendência separadamente.
