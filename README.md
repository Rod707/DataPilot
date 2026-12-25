# DataPilot

Painel interativo de análise de vendas com assistente conversacional em IA, desenvolvido como desafio de projeto final de Python e IA na **DIO (Digital Innovation One)**.

## Funcionalidades

- **Painel de Vendas (`Painel`)**
  - Filtro interativo por **categorias** na barra lateral (`st.pills`).
  - Indicadores principais (KPIs): **Receita total** (com gráfico de área integrado), **Pedidos concluídos** e **Ticket médio**.
  - Gráfico interativo de **Receita por mês** construído com Plotly.
- **Converse com os dados (`Converse com os dados`)**
  - Interface de chat integrada ao **OpenRouter** para fazer perguntas em português sobre os indicadores calculados a partir da base de vendas.
  - Respostas fundamentadas exclusivamente nas métricas reais processadas, evitando alucinações.
- **Pipeline de Pré-processamento (ETL)**
  - Conversão de datas, criação da coluna `mes`, padronização de `status`, remoção de duplicatas e cálculo de `receita` (`quantidade * preco_unitario`).

## Tecnologias Utilizadas

- **Python** `>= 3.14`
- **Streamlit** — interface web multipágina (`st.navigation`, `st.Page`, `st.chat_input`, `st.chat_message`)
- **Pandas** — tratamento de dados e cálculo de métricas
- **Plotly** — visualização interativa de séries temporais
- **OpenRouter SDK** — integração com modelos de linguagem (LLMs)
- **python-dotenv** — gerenciamento de variáveis de ambiente
- **uv** — gerenciamento de ambiente virtual e dependências

## Estrutura do Projeto

```text
DataPilot/
├── data/
│   └── sales.csv              # Base de dados bruta
├── data_processed/
│   └── sales_clean.csv        # Base tratada pelo pipeline de ETL
├── src/
│   ├── app.py                 # Interface Streamlit (Painel e Chat)
│   ├── llm.py                 # Construção de contexto/prompt e integração com OpenRouter
│   ├── metrics.py             # Funções de cálculo dos indicadores de vendas
│   └── preprocess.py          # Script de extração, limpeza e exportação dos dados
├── main.py                    # Ponto de entrada da aplicação
├── pyproject.toml             # Configuração do projeto e dependências
└── .gitignore
```

## Como Executar Localmente

### 1. Pré-requisitos
- Python 3.14 ou superior
- [uv](https://docs.astral.sh/uv/) instalado (recomendado)
- Uma chave de API do [OpenRouter](https://openrouter.ai/) para usar o chat

### 2. Instale as dependências
Na pasta do projeto, execute:

```bash
uv sync
```

### 3. Configure as variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto com sua chave do OpenRouter:

```env
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openai/gpt-4o-mini
```

> A variável `OPENROUTER_MODEL` é opcional (o padrão configurado em `src/llm.py` é `openai/gpt-4o-mini`).

### 4. Execute o pré-processamento dos dados (opcional)
O arquivo tratado já está em `data_processed/sales_clean.csv`, mas você pode gerá-lo novamente a partir de `data/sales.csv` com:

```bash
uv run python src/preprocess.py
```

### 5. Inicie a aplicação

```bash
uv run streamlit run main.py
```

A aplicação ficará disponível no navegador em `http://localhost:8501`.

## Indicadores Calculados

As funções em `src/metrics.py` calculam os seguintes indicadores sobre os pedidos com status `concluido` (além da taxa de cancelamento sobre o total):

- **Receita total** (`total_revenue`)
- **Total de pedidos concluídos** (`total_orders`)
- **Ticket médio** (`average_ticket_value`)
- **Produtos vendidos** (`products_sold`)
- **Clientes únicos** (`unique_clients`)
- **Taxa de cancelamento (%)** (`cancellation_fee`)
- **Receita mensal** (`monthly_revenue`)
