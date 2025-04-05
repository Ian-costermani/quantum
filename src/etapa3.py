from dotenv import load_dotenv
import os
from openai import OpenAI
import pdfplumber
import json
import re

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def descobrir_paginas():
    document_sections = {
    "arquivo": "R52746800000150.pdf",
    "segmentos": {
        "regulamento": {
        "pagina_inicio": 1,
        "pagina_fim": 1,
        "titulo_parte": "REGULAMENTO DO RKO FUNDO DE INVESTIMENTO EM COTAS DE FUNDO DE INVESTIMENTO EM DIREITOS CREDITÓRIOS PADRONIZADO",
        "topicos": [
            "investimento",
            "fundo",
            "0001",
            "cnpj",
            "11"
        ]
        },
        "anexos": [
        {
            "pagina_inicio": 2,
            "pagina_fim": 22,
            "titulo_parte": "ANEXO I ........................................................................................................................ 23",
            "topicos": [
            "fundo",
            "cotistas",
            "cotas",
            "assembleia",
            "classe"
            ]
        },
        {
            "pagina_inicio": 23,
            "pagina_fim": 40,
            "titulo_parte": "ANEXO I",
            "topicos": [
            "fundo",
            "cotas",
            "direitos",
            "creditórios",
            "fidc"
            ]
        }
        ],
        "apendices": [
        {
            "pagina_inicio": 41,
            "pagina_fim": 46,
            "titulo_parte": "APÊNDICE DAS COTAS SENIORES",
            "topicos": [
            "cotas",
            "seniores",
            "série",
            "valor",
            "administradora"
            ]
        }
        ]
    }
    }

    fields_description = """
        a. Nome do fundo
        - Chave JSON: nome_fundo
        - Tipo: textual
        - Definição: Denominação social definido no cadastro da CVM
        - Formato: nome completo ou “Não informado”

        b. Forma de condomínio:
        - Chave JSON: forma_condominio
        - Tipo: classes
        - Definição: Define se os cotistas podem resgatar suas cotas a qualquer momento (condomínio aberto) ou apenas no vencimento do fundo (condomínio fechado)
        - Formato: “Aberto” ou “Fechado” ou “Não informado”

        c. Performance:
        - Chave JSON: performance
        - Tipo: composto
        - Subcampos:
            1. índice_performance:
                - Tipo: textual
                - Definição: Parâmetro financeiro (CDI, Ibovespa, IPCA, etc) ou “Não possui”
            2. taxa_performance:
                - Tipo: numérico
                - Definição: Taxa cobrada sobre o que exceder o percentual de referência
                - Formato: “0,5” (representando 0,5%) ou “-1”

        d. Taxa de administração:
        - Chave JSON: taxa_administracao
        - Tipo: numérico
        - Definição: Taxa pelos serviços de administração do fundo
        - Formato: “0,5” ou “Não informado”

        e. Taxa de administração financeira:
        - Chave JSON: adm_financeira
        - Tipo: numérico
        - Definição: Valor monetário em reais para serviços de administração
        - Formato: valor inteiro ou “Não se aplica”

        f. Fim do Exercício Social:
        - Chave JSON: fim_exercicio_social
        - Tipo: classes
        - Definição: Mês em que os resultados são apurados
        - Formato: Nome do mês ou “Não informado”
    """

    prompt = f"""
    Tenho o seguinte dicionário extraído de um documento:

    {json.dumps(document_sections, indent=2, ensure_ascii=False)}

    Além disso, tenho os seguintes campos que desejo localizar
    com base nos tópicos indicados nas seções:

    {fields_description}

    Me retorne um JSON onde cada chave representa o campo, e o valor é uma **lista de páginas** (números inteiros) onde devo procurar essas informações. Use o raciocínio baseado nos títulos e na natureza dos campos, mas retorne **apenas o JSON estruturado como abaixo**:

    Exemplo de formato esperado:

    {{
    "nome_fundo": [1],
    "forma_condominio": [2, 3, 4],
    "performance": [41, 42, 43],
    "taxa_administracao": [41, 42, 43],
    "adm_financeira": [41, 42, 43],
    "fim_exercicio_social": [1]
    }}

    Se não souber onde a informação pode estar, coloque as páginas com mais chance dela estar
    """

    response = client.chat.completions.create(
        model="gpt-4o", 
        messages=[
            {
                "role": "system",
                "content": "Você é um assistente especializado em extrair informações de documentos com base em dicionários estruturados e tópicos."
            },
            {"role": "user", "content": prompt}
        ]
    )

    # Exibe a resposta do modelo
    return(response.choices[0].message.content)

def extrair_texto_por_campo(pdf_path: str, paginas_por_campo: dict) -> dict:
    textos_por_campo = {}

    with pdfplumber.open(pdf_path) as pdf:
        for campo, lista_paginas in paginas_por_campo.items():
            texto = ""
            for pagina_num in lista_paginas:
                if 1 <= pagina_num <= len(pdf.pages):
                    pagina = pdf.pages[pagina_num - 1]  
                    texto += pagina.extract_text() or ""
                    texto += "\n\n"
                else:
                    print(f"[Aviso] Página {pagina_num} não existe no PDF.")
            textos_por_campo[campo] = texto.strip()

    return textos_por_campo

def gerar_prompt_campos(textos_por_campo: dict) -> str:
    return f"""
Com base nos textos extraídos do documento abaixo, preencha os seguintes campos no formato JSON.
Se alguma informação não estiver clara ou ausente, use os padrões abaixo:

Campos esperados:

{{
  "nome_fundo": "...",                // textual, ou "Não informado"
  "forma_condominio": "...",         // "Aberto", "Fechado" ou "Não informado"
  "performance": {{
    "indice_performance": "...",     // exemplo: "CDI", "Ibovespa", ou "Não possui"
    "taxa_performance": ...          // número decimal ou -1
  }},
  "taxa_administracao": ...,         // número decimal ou "Não informado"
  "adm_financeira": ...,             // inteiro ou "Não se aplica"
  "fim_exercicio_social": "..."      // mês por extenso ou "Não informado"
}}

Textos extraídos por campo:
{json.dumps(textos_por_campo, indent=2, ensure_ascii=False)}
"""


resposta_raw = descobrir_paginas().strip()

# DEBUG: mostra a resposta recebida
print("\n=== RESPOSTA GPT ORIGINAL ===\n")
print(resposta_raw)

# Tenta extrair apenas o conteúdo JSON puro da resposta usando regex
match = re.search(r"\{.*\}", resposta_raw, re.DOTALL)

if match:
    json_str = match.group(0)
    try:
        paginas_por_campo = json.loads(json_str)
    except json.JSONDecodeError as e:
        print(f"\n❌ Erro ao decodificar JSON: {e}")
        exit()
else:
    print("\n❌ JSON não encontrado na resposta.")
    exit()
    
pdf_path = "Documentos FIDC/R52746800000150.pdf"
textos = extrair_texto_por_campo(pdf_path, paginas_por_campo)
prompt = gerar_prompt_campos(textos)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "Você é um assistente que extrai informações estruturadas de textos legais e regulatórios."},
        {"role": "user", "content": prompt}
    ]
)

resposta = response.choices[0].message.content
print("\n=== RESPOSTA GPT ===\n")
print(resposta)