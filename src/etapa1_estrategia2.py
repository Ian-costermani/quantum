from utils.pdf2txt import pdf_para_txt_com_paginas
from utils.txt_processing import processar_varios_documentos

pdf_folder = 'data/docs'
txt_folder = 'data/txts'
json_folder = 'data/jsons'

pdf_para_txt_com_paginas(pdf_folder, txt_folder)
processar_varios_documentos(txt_folder, json_folder)