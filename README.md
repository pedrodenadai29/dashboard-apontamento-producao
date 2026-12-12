# Dashboard de Apontamento de Produtos

**Visibilidade:** pública · **Branch principal:** `main` · **Categoria:** dashboard local de produção

Aplicação local em Python/Dash para acompanhar a movimentação de produtos entre etapas de produção, visualizar indicadores do fluxo e manter um histórico das transferências realizadas.

## Fluxo produtivo configurado

A versão atual trabalha com cinco etapas fixas, nesta ordem:

1. SETOR MONTAGEM DE BASE
2. SETOR DE PINTURA
3. SETOR ACABAMENTO FINAL
4. SETOR DE EXPEDIÇÃO
5. PRODUTO LIBERADO

Ao clicar no botão de um produto, o sistema registra a movimentação para a etapa seguinte. O fluxo e os nomes dos setores estão definidos diretamente no script.

## Funcionalidades

- Visualização dos produtos agrupados por setor.
- Movimentação manual de um produto para a próxima etapa.
- Pesquisa textual de produtos.
- Indicadores de total de produtos, itens em andamento, finalizados e percentual de progresso.
- Registro de cada movimentação com produto, origem, destino e data/hora.
- Ação **ATUALIZAR** para exportar o estado atual para uma planilha Excel.
- Ação **REINICIAR** para recarregar a distribuição da planilha inicial.

## Entrada de dados

O arquivo inicial é uma planilha `.xlsx` organizada por linhas:

- Primeira coluna: nome do setor.
- Colunas seguintes: códigos ou identificadores dos produtos presentes naquele setor.
- Os nomes dos setores precisam corresponder aos cinco nomes fixados no código.
- Códigos de produtos com zeros à esquerda devem estar armazenados como texto na planilha; a conversão para texto feita depois da leitura não recupera zeros que o Excel tenha armazenado como número.

O repositório contém o exemplo `apontamento-inicial.xlsx`. Entretanto, o script procura o arquivo `apontamento_inicial.xlsx` (com sublinhado) na Área de Trabalho do Windows. Copie/renomeie o exemplo para esse nome ou altere o caminho em `initial_state` no arquivo `APONTAMENTO-DE-PRODUTOS.py`.

## Arquivos de saída

- `historico_movimentacoes.xlsx`: histórico acumulado das movimentações, com as colunas `Produto`, `Origem`, `Destino` e `DataHora`.
- `apontamento_final.xlsx`: fotografia atual dos produtos por setor, exportada pela ação **ATUALIZAR**.

Os dois caminhos de saída estão fixados no código em `C:\Users\pcicilini.CORP\Desktop`. O histórico também utiliza esse caminho. Ajuste `CAMINHO_HISTORICO` e o parâmetro `caminho_saida` se o diretório do computador for diferente.

Os arquivos de exemplo do repositório usam hífens (`historico-movimentacoes.xlsx` e `apontamento-final.xlsx`); os nomes usados durante a execução possuem sublinhados.

## Requisitos e instalação

- Python 3.8 ou superior.
- Dash.
- Dash Bootstrap Components.
- Pandas.
- OpenPyXL para leitura e gravação de arquivos `.xlsx`.

Instale as dependências:

~~~bash
pip install dash dash-bootstrap-components pandas openpyxl
~~~

## Executar

1. Coloque a planilha inicial no caminho e com o nome esperados, ou ajuste a constante no script.
2. Abra o terminal na pasta do projeto.
3. Execute:

~~~bash
python APONTAMENTO-DE-PRODUTOS.py
~~~

O Dash iniciará o servidor local; acesse o endereço informado no terminal (por padrão, `http://127.0.0.1:8050`).

A interface utiliza folhas de estilo Bootstrap e Font Awesome externas. A conexão com a internet é necessária para carregar esses recursos visuais.

## Prévia

![Dashboard de apontamento](previa-dashboard.png)

![Planilha inicial](previa-inicial.png)

![Planilha exportada](previa-final.png)

![Histórico de movimentações](previa-historico.png)

## Arquitetura e limites da versão atual

- Aplicação Dash executada localmente, com estado operacional mantido durante a execução.
- Persistência baseada em arquivos Excel locais; não há banco de dados integrado nesta versão.
- Não há autenticação, controle de acesso por setor ou sincronização automática com TOTVS, SAP ou APS no código atual.
- O botão de movimentação segue a sequência fixa de setores; não é um editor livre de rotas.
- O modo `debug=True` está habilitado no script para desenvolvimento. Não exponha o servidor diretamente à rede sem implementar controles de segurança e acesso.