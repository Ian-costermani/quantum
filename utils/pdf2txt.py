import os
import pdfplumber

def pdf_para_txt_com_paginas(pdf_folder, txt_folder):
    """
    Converte arquivos PDF em arquivos de texto, preservando a numeração das páginas.
    
    Parâmetros:
    pdf_folder (str): Caminho do diretório contendo os arquivos PDF.
    txt_folder (str): Caminho do diretório onde os arquivos de texto serão salvos.
    
    """
    os.makedirs(txt_folder, exist_ok=True)
    
    try:
        for filename in os.listdir(pdf_folder):
            if filename.lower().endswith('.pdf'):
                pdf_path = os.path.join(pdf_folder, filename)
                txt_path = os.path.join(txt_folder, f"{os.path.splitext(filename)[0]}.txt")
                
                with pdfplumber.open(pdf_path) as pdf:
                    with open(txt_path, 'w', encoding='utf-8') as f:
                        for i, pagina in enumerate(pdf.pages):
                            texto = pagina.extract_text()
                            f.write(f"[PAGINA {i+1}]\n")
                            f.write(texto if texto else '')
                            f.write("\n\n")
                print(f"Texto extraído com sucesso para: {txt_path}")
    except Exception as e:
        print(f"Erro inesperado: {str(e)}")
