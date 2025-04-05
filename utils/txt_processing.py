import re
import json
from pathlib import Path
from typing import List, Tuple, Dict, Union


def carregar_arquivo_texto(caminho: str) -> str:
    """
    Lê o conteúdo de um arquivo de texto e retorna como string.
    """
    return Path(caminho).read_text(encoding='utf-8')


def dividir_em_paginas(texto: str) -> List[Tuple[int, str]]:
    """
    Divide o texto em páginas com base no padrão [PAGINA X].
    """
    paginas = re.findall(r"\[PAGINA (\d+)\](.*?)(?=\[PAGINA \d+\]|$)", texto, re.DOTALL)
    return [(int(num), conteudo) for num, conteudo in paginas]


def extrair_titulo_regulamento(conteudo_pagina: str) -> str:
    """
    Recebe o conteúdo da primeira página e retorna o título do regulamento.
    Junta as linhas iniciais que estão em letras maiúsculas.
    """
    linhas = conteudo_pagina.splitlines()
    titulo = []
    for linha in linhas:
        linha_limpa = linha.strip()
        if linha_limpa and linha_limpa == linha_limpa.upper() and len(linha_limpa) >= 3:
            titulo.append(linha_limpa)
        else:
            if titulo:
                break
    return " ".join(titulo)


def detectar_segmentos(paginas: List[Tuple[int, str]]) -> List[Tuple[str, int, str]]:
    """
    Detecta segmentos de anexos e apêndices nas páginas.
    """
    segmentos = []
    for num, conteudo in paginas:
        for linha in conteudo.splitlines():
            linha_limpa = linha.strip()
            if not linha_limpa:
                continue
            if linha_limpa == linha_limpa.upper():
                if linha_limpa.startswith("ANEXO"):
                    segmentos.append(("anexo", num, linha_limpa))
                    break
                elif linha_limpa.startswith("APÊNDICE"):
                    segmentos.append(("apendice", num, linha_limpa))
                    break
    return sorted(segmentos, key=lambda x: x[1])


def construir_segmentos(paginas: List[Tuple[int, str]],
                        segmentos_detectados: List[Tuple[str, int, str]]) -> Dict[str, Union[dict, List[dict]]]:
    """
    Constrói o dicionário final de segmentos com início, fim e título.
    """
    segmentos = {
        "regulamento": None,
        "anexos": [],
        "apendices": []
    }

    # Define o fim da parte de regulamento
    if segmentos_detectados:
        primeira_parte = segmentos_detectados[0][1]
    else:
        primeira_parte = paginas[-1][0] + 1

    titulo_regulamento = extrair_titulo_regulamento(next(conteudo for num, conteudo in paginas if num == 1))

    segmentos["regulamento"] = {
        "pagina_inicio": 1,
        "pagina_fim": primeira_parte - 1,
        "titulo_parte": titulo_regulamento
    }

    for i, (tipo, pagina_inicio, titulo) in enumerate(segmentos_detectados):
        if i < len(segmentos_detectados) - 1:
            pagina_fim = segmentos_detectados[i+1][1] - 1
        else:
            pagina_fim = paginas[-1][0]

        entrada = {
            "pagina_inicio": pagina_inicio,
            "pagina_fim": pagina_fim,
            "titulo_parte": titulo
        }

        if tipo == "anexo":
            segmentos["anexos"].append(entrada)
        elif tipo == "apendice":
            segmentos["apendices"].append(entrada)

    return segmentos


def processar_documento_texto(caminho_arquivo: str) -> Dict:
    """
    Pipeline completo para processar o documento e retornar os segmentos estruturados.
    """
    texto = carregar_arquivo_texto(caminho_arquivo)
    paginas = dividir_em_paginas(texto)
    segmentos_detectados = detectar_segmentos(paginas)
    return construir_segmentos(paginas, segmentos_detectados)


def salvar_resultado_json(dados: Dict, caminho_saida: str):
    """
    Salva os dados como arquivo JSON.
    """
    with open(caminho_saida, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)

def processar_varios_documentos(pasta_entrada: str, pasta_saida: str):
    """
    Processa todos os arquivos .txt da pasta de entrada e salva arquivos .json na pasta de saída.
    """
    Path(pasta_saida).mkdir(parents=True, exist_ok=True)

    for arquivo in Path(pasta_entrada).glob("*.txt"):
        dados = processar_documento_texto(arquivo)
        caminho_saida = Path(pasta_saida) / (arquivo.stem + ".json")
        salvar_resultado_json(dados, caminho_saida)
        print(f"Arquivo processado e salvo: {caminho_saida}")