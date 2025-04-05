import spacy
from gensim import corpora, models
import numpy as np
from itertools import tee

# Carregar modelo de linguagem do spaCy
nlp = spacy.load('pt_core_news_sm')