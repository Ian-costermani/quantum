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

### 3. Estratégias Detalhadas por Etapa do Projeto

A seguir, detalhamos as possíveis estratégias utilizadas para cada etapa do projeto:

#### 3.1. Etapa 1: Separação do Documento e Extração de Títulos

Foram adotadas duas estratégias para lidar com a extração de texto dos documentos, considerando que os arquivos em PDF variam significativamente em estrutura e formatação. Como os dados textuais provenientes de diferentes fontes nem sempre seguem um padrão uniforme, testamos duas abordagens distintas para verificar a extração correta do conteúdo.

Uma vez que não foi encontrada uma solução única que funcionasse de forma consistente para todos os documentos, optamos por seguir testando essas abordagens com o objetivo de encontrar a melhor adaptação para grupos específicos de documentos.

Estratégia 1: Utilização da biblioteca pdfplumber para extrair o texto página por página. Após a extração, verificava-se se o início do texto continha palavras-chave como "regulamento", "anexo" ou "apêndice". Caso nenhuma dessas expressões fosse identificada, era registrado que as seções esperadas do documento não foram encontradas.

Essa abordagem apresenta limitações claras, especialmente por depender de uma verificação simples do título para identificar corretamente as seções. Ainda assim, optamos por utilizá-la como forma de obter dados preliminares que permitissem avançar para as etapas seguintes do processo. A estratégia mostrou resultados satisfatórios principalmente nas páginas iniciais e finais dos documentos.

Como resultado, foi gerado um dicionário contendo as informações de cada seção identificada — incluindo o título, e as páginas inicial e final — além de uma lista com o texto extraído de cada página.


Estratégia 3: utilizando a biblioteca pymupdf4llm, foram extraídos os textos do documento em formato markdown, buscando encontrar o título de cada parte do documento utilizando o uso de negrito e maiusculo (verificando strings que continham "REGULAMENTO", "ANEXO" ou "APÊNDICE"). Essa estratégia, no entanto, apresentava uma limitação para encontrar a página respectiva de cada parte ao qual estava associado o texto.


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
    *   A API do GPT (com a chave fornecida) [3] poderia ser utilizada para resumir o conteúdo de cada seção e extrair os principais tópicos. Instruções específicas seriam fornecidas à API para identificar os 5 principais assuntos.
*   **Seleção dos Top 5:**
    *   A seleção dos 5 principais tópicos pode ser baseada na frequência dos termos ou na relevância identificada por modelos de PLN ou pela API do GPT.
*   **Formato de Saída:**
    *   A saída desta etapa é novamente um JSON, estendendo a estrutura da Etapa 1 para incluir uma lista dos 5 principais tópicos identificados para cada parte do documento [7-9].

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