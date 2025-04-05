import pdfplumber

def pdf_para_txt_com_paginas(pdf_path, txt_saida):
    try:
        with pdfplumber.open(pdf_path) as pdf:
            with open(txt_saida, 'w', encoding='utf-8') as f:
                for i, pagina in enumerate(pdf.pages):
                    texto = pagina.extract_text()
                    f.write(f"[PAGINA {i+1}]\n")
                    f.write(texto if texto else '')
                    f.write("\n\n")
        print(f"Texto extraído com sucesso para: {txt_saida}")
    except Exception as e:
        print(f"Erro inesperado: {str(e)}")

pdf_para_txt_com_paginas("/Users/alexandrecesarba/Documents/Hackathon Quantum/Documentos_FIDC/R24986620000100.pdf", "saida.txt")