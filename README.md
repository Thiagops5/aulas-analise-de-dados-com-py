# Análise de Dados com Python

Repositório com os estudos, exercícios e projetos práticos desenvolvidos nas aulas de **Análise de Dados com Python**, realizados entre **fevereiro e junho de 2026**.

Todo o conteúdo aprendido até **junho de 2026** — originalmente desenvolvido em notebooks do Google Colab — foi revisado, corrigido e reorganizado em **10 módulos progressivos** com scripts Python (`.py`) individuais, prontos para execução local.

---

## Período de Estudo

- **Início:** Fevereiro de 2026
- **Conclusão do ciclo atual:** Junho de 2026
- **Escopo:** Fundamentos da linguagem Python aplicados à manipulação, estatística descritiva, visualização e pré-processamento de dados.

---

## O que foi Aprendido e Desenvolvido

### Bloco 1 — Fundamentos de Python (Aulas 01 a 06)

- **Aula 01 — Fundamentos e Condicionais (`aula_01_fundamentos_e_condicionais/`)**
  - Entrada e saída de dados com `input()` e `print()`, conversão de tipos (`int` e `float`), operadores lógicos (`and`) e estruturas condicionais (`if`, `elif`, `else`).
  - *O que foi feito:* verificador de temperatura ambiente, somador de valores, calculadora de vantagem **Álcool vs. Gasolina** (regra dos 70%) e validador de condições ideais de temperatura/umidade para cultivo de cogumelos champignon.

- **Aula 02 — Strings e Matemática (`aula_02_strings_e_matematica/`)**
  - Concatenação, contagem de caracteres (`len()`), conversão para maiúsculas (`.upper()`), fatiamento de texto (`.split()`), formatação de casas decimais e uso do módulo `math` (`sqrt`, `pi`, potenciação `**` e resto `%`).
  - *O que foi feito:* manipulador de nome composto e CPF, demonstração de operadores matemáticos e cálculo da **área de um triângulo pela Fórmula de Heron** com validação dos lados.

- **Aula 03 — Laços de Repetição e Aleatoriedade (`aula_03_lacos_de_repeticao_e_random/`)**
  - Estruturas de repetição `for` com `range()` (incremento e decremento), iteração sobre strings, laço `while` com acumulador e geração de valores aleatórios com o módulo `random` (`random`, `randint`, `choice`).
  - *O que foi feito:* somador contínuo até decisão do usuário e programas de sorteio de produtos e participantes.

- **Aula 04 — Tuplas e Listas (`aula_04_tuplas_e_listas/`)**
  - Diferença entre coleções imutáveis (`tuple`) e mutáveis (`list`), indexação, fatiamento (*slicing*), ordenação (`.sort()`), inserção (`.append()`, `.insert()`), remoção (`del`, `.remove()`) e *list comprehension*.
  - *O que foi feito:* gerenciamento de listas de candidatos e duas versões do **sorteio do organizador de um churrasco** (entrada separada por vírgula e cadastro interativo com `while`).

- **Aula 05 — Funções (`aula_05_funcoes/`)**
  - Modularização de código com `def` e `return`, passagem de parâmetros e tratamento de erros com `try`/`except`.
  - *O que foi feito:* funções para as quatro operações matemáticas, **calculadora interativa** com menu e **conversores de moeda** (Real ↔ Dólar e Real ↔ Euro).

- **Aula 06 — Dicionários (`aula_06_dicionarios/`)**
  - Armazenamento de dados estruturados em pares `chave: valor` (`dict`), leitura, adição, atualização e iteração com `.items()`.
  - *O que foi feito:* manipulação de cadastro de pessoa e sistema de **ficha completa de veículo**.

### Bloco 2 — Análise de Dados com Python (Aulas 07 a 10)

- **Aula 07 — Pandas e Tabela de Frequência (`aula_07_pandas_e_tabela_de_frequencia/`)**
  - Carregamento de bases com `pydataset` (dataset clássico **Iris**), inspeção inicial (`head()`, `info()`), tabelas de frequência com `pd.crosstab()`, cálculo de amplitude, divisão em intervalos de classe com `pd.cut()` e frequências acumuladas com `numpy.cumsum()`.
  - *O que foi feito:* análise exploratória do dataset Iris e construção de tabela completa de distribuição de frequências (absoluta, acumulada, relativa e percentual acumulado).

- **Aula 08 — Estatística Descritiva (`aula_08_estatistica_descritiva/`)**
  - Medidas de tendência central (**média, mediana e moda**) e medidas de dispersão (**amplitude, variância e desvio padrão**) com `pandas` e `statistics`, além da leitura direta de planilhas públicas do **Google Sheets** em formato CSV.
  - *O que foi feito:* cálculo estatístico em listas numéricas, análise da planilha de **Salário e Peso** e análise de preços de imóveis (**Airbnb Berlin**).

- **Aula 09 — Visualização de Dados (`aula_09_visualizacao_de_dados/`)**
  - Construção de gráficos estatísticos com `seaborn` e `matplotlib`: gráficos de dispersão múltipla (**pairplot**) e **mapa de calor (heatmap)** a partir da matriz de correlação (`df.corr(numeric_only=True)`).
  - *O que foi feito:* visualização das relações entre preço, número de avaliações e disponibilidade anual no dataset de imóveis, acompanhada de interpretação estatística.

- **Aula 10 — Pré-processamento e Limpeza de Dados (`aula_10_pre_processamento_e_limpeza_de_dados/`)**
  - Remoção de colunas irrelevantes (`drop`), codificação de variáveis categóricas com **One-Hot Encoding** (`pd.get_dummies` com e sem `drop_first=True`), detecção de valores nulos (`isnull().sum()`), imputação de dados ausentes (`fillna` pela média, pela moda e por valor fixo) e exclusão de registros incompletos (`dropna`).
  - *O que foi feito:* pipeline completo de limpeza no dataset de imóveis e questionário prático de revisão com os 7 conceitos essenciais de pré-processamento.

---

## Como Rodar o Projeto e Ver os Conceitos na Prática

> **Observação:** Este projeto **não precisa de arquivo `.env` nem chaves de API**. As planilhas do Google Sheets utilizadas nas Aulas 08 a 10 são públicas (basta ter conexão com a internet para carregá-las).

### 1. Pré-requisitos

- **Python 3.12 a 3.14** instalado (recomendado Python 3.14 estável).
- Acesso à internet para instalar pacotes e carregar as planilhas públicas das Aulas 08 a 10.

### 2. Preparar o ambiente virtual e instalar as bibliotecas

No terminal **PowerShell (Windows)**, dentro da pasta do repositório:

```powershell
# 1. Criar o ambiente virtual (caso ainda não exista a pasta .venv)
py -3.14 -m venv .venv

# 2. Ativar o ambiente virtual
.\.venv\Scripts\Activate.ps1

# 3. Instalar todas as bibliotecas necessárias (pandas, numpy, matplotlib, seaborn, pydataset)
pip install -r requirements.txt
```

*(No Linux/macOS, ative com `source .venv/bin/activate`.)*

### 3. Executar os scripts para ver cada conceito funcionando

Com o ambiente virtual ativado, rode qualquer arquivo usando `python <caminho_do_arquivo>`:

```powershell
# Fundamentos e condicionais (Aula 01)
python aula_01_fundamentos_e_condicionais\04_exercicio_alcool_ou_gasolina.py

# Strings e módulo math / Fórmula de Heron (Aula 02)
python aula_02_strings_e_matematica\03_exercicio_area_triangulo.py

# Laços de repetição e sorteios com random (Aula 03)
python aula_03_lacos_de_repeticao_e_random\06_exercicio_sorteio_pessoas_e_produtos.py

# Tuplas, listas e sorteio do churrasco (Aula 04)
python aula_04_tuplas_e_listas\04_exercicio_churrasco_loop_while.py

# Funções: calculadora e conversores de moeda (Aula 05)
python aula_05_funcoes\03_exercicio_calculadora.py
python aula_05_funcoes\04_exercicio_conversor_dolar.py

# Dicionários: ficha de veículo (Aula 06)
python aula_06_dicionarios\02_exercicio_ficha_veiculo.py

# Pandas e tabela de frequência completa no dataset Iris (Aula 07)
python aula_07_pandas_e_tabela_de_frequencia\04_tabela_frequencia_completa_bins.py

# Estatística descritiva com Google Sheets - Salário e Peso (Aula 08)
python aula_08_estatistica_descritiva\03_estatistica_google_sheets_salarios.py

# Visualização de dados - abre os gráficos Pairplot e Heatmap na tela (Aula 09)
python aula_09_visualizacao_de_dados\03_exercicio_analise_completa_imoveis.py

# Pré-processamento, One-Hot Encoding e limpeza de valores faltantes (Aula 10)
python aula_10_pre_processamento_e_limpeza_de_dados\02_one_hot_encoding.py
python aula_10_pre_processamento_e_limpeza_de_dados\05_questionario_revisao_pre_processamento.py
```

---

## Estrutura de Pastas

```text
aulas-analise-de-dados-com-py/
├── aula_01_fundamentos_e_condicionais/
├── aula_02_strings_e_matematica/
├── aula_03_lacos_de_repeticao_e_random/
├── aula_04_tuplas_e_listas/
├── aula_05_funcoes/
├── aula_06_dicionarios/
├── aula_07_pandas_e_tabela_de_frequencia/
├── aula_08_estatistica_descritiva/
├── aula_09_visualizacao_de_dados/
├── aula_10_pre_processamento_e_limpeza_de_dados/
├── notebooks_originais/      # Backup dos 5 notebooks .ipynb originais do Colab
├── requirements.txt          # Bibliotecas necessárias para execução
├── .gitignore
└── README.md
```
