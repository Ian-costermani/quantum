# Hackathon Quantum 2025 - Grupo 2 💻

## Passo a Passo para Execução e Estratégias do Projeto

Este documento descreve os passos necessários para executar os arquivos do projeto, instalar as bibliotecas exigidas e detalha as estratégias adotadas para cada etapa do hackathon Quantum.

### 1. Pré-requisitos e Instalação das Bibliotecas

Antes de executar o projeto, certifique-se de ter o Python instalado em seu ambiente. Em seguida, siga os passos abaixo para instalar as bibliotecas necessárias:

1.  **Navegue até o diretório do projeto:** Abra o terminal ou prompt de comando e navegue até a pasta raiz do projeto `quantum-hackathon-group2`.

2.  **Instale as dependências:** Utilize o arquivo `requirements.txt` para instalar todas as bibliotecas necessárias. Execute o seguinte comando no terminal:

    ```bash
    pip install -r requirements.txt
    ```

### 2. Execução dos Arquivos do Projeto

1.  **Etapa 1: Separação do Documento e Extração de Títulos:** Um script é responsável por ler os arquivos de regulamentos em formato PDF, convertendo cada página em texto com marcação explícita de numeração. Em seguida, o conteúdo textual é analisado para identificar as diferentes seções do documento: regulamento principal, anexos e apêndices. Para isso, são aplicadas regras baseadas em padrões de formatação, como o uso de caixa alta para títulos e o prefixo “ANEXO” ou “APÊNDICE”. O título do regulamento é extraído a partir das primeiras linhas em letras maiúsculas da primeira página. Ao final, cada seção é estruturada com informações de título, página de início e fim. A saída esperada dessa etapa é um arquivo no formato JSON, contendo a organização do documento em blocos bem definidos, conforme o modelo especificado.

2.  **Etapa 2: Identificação de Assuntos/Tópicos:** Um segundo script pode receber como entrada a saída da Etapa 1 (ou o próprio documento e sua estrutura identificada) e analisar o conteúdo de cada parte para identificar os principais assuntos/tópicos tratados. O objetivo é selecionar ao menos os 5 principais tópicos para cada parte [5, 6]. A saída esperada para esta etapa é uma extensão do JSON da Etapa 1, incluindo uma lista de tópicos para cada parte [7-9].

3.  **Etapa 3: Leitura de Campos Específicos:** A etapa final envolve a escolha de campos a serem lidos nas diferentes partes do documento, com base nos resultados das etapas anteriores [7, 8]. As equipes podem optar por ler campos de diferentes níveis de dificuldade (fáceis, médios, difíceis) [3, 7]. A saída esperada é um JSON que inclui as informações das etapas anteriores, juntamente com os campos lidos e seus respectivos valores [8-12].

**Para executar os scripts:**

1.  Abra o terminal ou prompt de comando no diretório do projeto.
2.  Execute cada script Python na ordem correta, fornecendo os argumentos necessários (por exemplo, o caminho para o arquivo do regulamento).

    Exemplo (assumindo que os scripts se chamem `etapa1.py`, `etapa2.py`, `etapa3.py`):

    ```bash
    python etapa1.py <caminho_para_regulamento.pdf>
    python etapa2.py <arquivo_saida_etapa1.json>
    python etapa3.py <arquivo_saida_etapa2.json>
    ```
3. Caso o arquivo seja um Jupyter Notebook, como "etapa2_estrategia2.ipynb", basta executar para rodar todas as células. Isso é devidamente importante, pois algumas funções dependem de outras funções auxiliares.

### 3. Estratégias Detalhadas por Etapa do Projeto

A seguir, detalhamos as possíveis estratégias utilizadas para cada etapa do projeto:

----

#### 3.1. Etapa 1: Separação do Documento e Extração de Títulos

Foram adotadsas 2 estrategias para lidar com a extracao de texto dos documentos. Tendo em vista que os PDFs variam em sua estrutura e formatação, uma vez que dados textuais vindos de diferentes fontes não necessariamente seguem o mesmo padrão, foram testadas duas abordagens para verificar a extração correta do conteúdo. Como não foi encontrada uma solução única que funcionasse para todos os documentos, seguimos testando com as abordagens buscando fucnionar para determinado grupo de documentos:

estrategia 1: utilizando a pdfplumber, extraindo o texto de cada página, e verificando se no início do texto extraído continha uma string contendo "regulamento", "anexo" ou "apêndice". Caso não fosse encontrado, seria informado que não foram encontradas as partes esperadas do documento. Essa estratégia claramente apresenta limitações, devido à precária verificação de título da parte para o respectivo regulamento, anexo ou apêndice. Entretanto, buscou-se utilizar essa estratégia para os documentos de forma a ter dados para passar para a próxima etapa, mesmo que de forma limitada, tendo em vista que apresentou resultados satisfatórios para as paginas inicias e finais. Assim, foi passada para a próxima etapa um dicionário contendo informações de cada parte encontrada para o documento, com o título e as páginas inicial e final. Além disso, foi passada tambem uma lista com o texto extraído de cada página.

estrategia 2: Para esta etapa, utilizou-se um Jupyter Notebook com a biblioteca `pdfplumber` para realizar a extração de texto dos arquivos PDF. A estratégia adotada seguiu as seguintes etapas:

- **Extração do texto página por página:** Cada página do PDF foi convertida em texto usando o `pdfplumber`, preservando a numeração explícita das páginas para garantir fácil rastreabilidade.

- **Identificação Automática de Segmentos:** Foram aplicadas expressões regulares e análise do texto extraído para identificar automaticamente as seções principais do documento ("REGULAMENTO", "ANEXO" e "APÊNDICE"). Os títulos das seções foram reconhecidos por padrões específicos como letras maiúsculas e presença das palavras-chave "ANEXO" ou "APÊNDICE".

- **Delimitação das Páginas:** Com base nos títulos identificados, o algoritmo determinou automaticamente as páginas inicial e final de cada segmento (regulamento, anexos, apêndices).

- **Saída estruturada:** A saída desta etapa é estruturada em formato JSON, contendo o título identificado para cada parte, bem como o intervalo de páginas correspondente. Essa estrutura permitiu uma análise simplificada e eficiente nas etapas subsequentes do projeto.


*   **Separação do Documento:**
    *   Utilizamos a biblioteca `pdfplumber` como ferramenta para leitura e manipulação de arquivos PDF. A estratégia pode envolver a análise da estrutura do PDF (por exemplo, através da identificação de quebras de página ou de padrões visuais) para delimitar as diferentes partes do documento: o regulamento principal, os anexos e os apêndices [4].
    *   Outra abordagem pode ser a busca por palavras-chave ou seções específicas (por exemplo, "ANEXO", "APÊNDICE") para identificar o início de cada parte.
*   **Extração de Títulos:**
    *   Após a separação das partes, a estratégia para extrair o título pode envolver a leitura do texto no início de cada seção. Poderiam ser utilizados padrões (como texto em tamanho de fonte maior, em negrito, ou centralizado) para identificar o título de cada parte [5].
    *   Expressões regulares (usando a biblioteca `re` [2]) podem ser empregadas para buscar padrões textuais que indiquem títulos de seções.
*   **Formato de Saída:**
    *   A biblioteca `json` [2] é utilizada para estruturar a saída dos dados no formato JSON esperado, contendo as páginas de início e fim e o título de cada regulamento, anexo e apêndice [6].

#### 3.2. Etapa 2: Identificação de Assuntos/Tópicos

*   **Análise de Conteúdo:**
    *   Para identificar os principais assuntos/tópicos, podem ter sido utilizadas técnicas de Processamento de Linguagem Natural (PLN).
    *   Uma estratégia pode envolver a tokenização do texto de cada parte, a remoção de stopwords (palavras comuns sem muito significado) e a contagem da frequência das palavras restantes. Os termos mais frequentes poderiam ser considerados como tópicos principais [6].
    *   Modelos de Machine Learning para análise de texto, como a identificação de entidades nomeadas ou a aplicação de algoritmos de agrupamento (clustering) de palavras, também poderiam ter sido utilizados (embora não explicitamente listados em `requirements.txt`, outras ferramentas são permitidas [3]).
    *   A seleção dos 5 principais tópicos pode ser baseada na frequência dos termos ou na relevância identificada por modelos de PLN.
*   **Formato de Saída:**
    *   A saída desta etapa é novamente um JSON, estendendo a estrutura da Etapa 1 para incluir uma lista dos 5 principais tópicos identificados para cada parte do documento [7-9].
    ---
    #### Etapa 2: Identificação de Assuntos/Tópicos (Estratégia 1)

    Nesta etapa, o conteúdo textual extraído e segmentado na Etapa 1 foi analisado utilizando técnicas de Processamento de Linguagem Natural (PLN):

    - **Tokenização e TF-IDF:** Para identificar as palavras mais relevantes em cada segmento, utilizou-se a técnica TF-IDF (`TfidfVectorizer`) com a remoção de stopwords em português, obtidas através do pacote `nltk`.

    - **Redução de Dimensionalidade:** Com a aplicação de `TruncatedSVD`, foi possível reduzir a dimensionalidade dos dados textuais, destacando assim os tópicos mais relevantes para cada parte do documento.

    - **Seleção dos tópicos principais:** Para cada segmento (regulamento, anexos, apêndices), foram extraídas automaticamente as 5 palavras mais significativas que representam os principais tópicos ou assuntos tratados na parte analisada.

    - **Saída estruturada:** O resultado dessa análise foi incorporado ao JSON produzido na Etapa 1, formando uma saída final estruturada, que incluiu a identificação dos tópicos mais relevantes para cada parte do documento, facilitando a etapa seguinte de leitura de campos específicos. **Entretanto, a saída não está 100% correta, visto que a segmentação de cada parte é feita com base na presença de um título, em maíusculo, onde nem sempre é o caso nesses documentos. 


#### 3.3. Etapa 3: Leitura de Campos Específicos

*   **Estratégias de Extração:**
    *   A extração de campos específicos pode envolver diferentes estratégias dependendo da natureza e dificuldade do campo [3, 7].
    *   **Campos Fáceis:** Para campos como "nome do fundo" ou "forma de condomínio" [15], a estratégia pode envolver a busca por palavras-chave específicas ou frases que geralmente precedem ou contêm essa informação. Expressões regulares podem ser eficazes aqui.
    *   **Campos Médios:** A extração do "objetivo" ou informações sobre a "gestão" [16, 17] pode exigir uma análise mais contextual do texto. Podem ser utilizadas técnicas de PLN para identificar a definição do objetivo ou para encontrar a razão social e o CNPJ da instituição gestora.
    *   **Campos Difíceis:** A extração dos "prazos de liquidez" [17-21] apresenta um desafio maior devido aos formatos específicos ("D+X", "D+X du") e às diferentes formas como essas informações podem ser expressas no texto. A estratégia aqui pode envolver uma combinação de busca por palavras-chave ("resgate", "aplicação", "dias úteis", "dias corridos"), análise da estrutura das frases e a aplicação de lógica para formatar a saída corretamente. Em casos de informações relativas a "x dias úteis/corridos da aplicação/resgate", pode ser necessário identificar o número de dias do evento principal (aplicação ou resgate) e somá-lo ao valor informado [14, 19].
    *   A API do GPT [3] pode ser uma ferramenta poderosa para extrair esses campos, especialmente os mais complexos, fornecendo instruções claras sobre o campo a ser extraído e o formato esperado.
*   **Associação a Partes do Documento:**
    *   É crucial associar os campos extraídos à parte específica do documento onde foram encontrados (regulamento, anexo ou apêndice) [7, 8]. Isso pode ser feito mantendo o contexto da seção durante o processo de leitura e extração.
*   **Formato de Saída:**
    *   O resultado final é um JSON que incorpora as informações das etapas anteriores e adiciona os campos extraídos com seus respectivos valores, seguindo as chaves JSON e formatos especificados [8-12]. Para campos compostos como "performance" ou "prazos_liquidez", a estrutura JSON aninhada é utilizada para representar os subcampos [12, 17].

Lembre-se que a eficiência e o custo da solução também são critérios de avaliação [3]. Portanto, a escolha das ferramentas e estratégias deve levar em consideração esses fatores. A documentação detalhada do código no pen drive de 32GB fornecerá informações mais precisas sobre as estratégias específicas implementadas pela equipe [13, 14].