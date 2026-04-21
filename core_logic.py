import os
import shutil
import re
from thefuzz import fuzz, process

def buscar_melhor_pasta(nome_arquivo, pastas_existentes, sensibilidade):
    # Limpeza para comparação
    nome_limpo = re.sub(r'^Assistir\s+|\[.*?\]|\(.*?\)', '', nome_arquivo, flags=re.IGNORECASE).strip()
    nome_base = re.split(r'(?i)\s+(-|Episódio|Season|Online|S\d+|E\d+|\d+)', nome_limpo)[0].strip()

    if not pastas_existentes:
        return nome_base, 0

    melhor_match, score = process.extractOne(nome_base, pastas_existentes, scorer=fuzz.token_sort_ratio)
    
    if score >= sensibilidade:
        return melhor_match, score
    else:
        return nome_base, score

import os
import shutil
import re
from thefuzz import fuzz, process

def buscar_melhor_pasta(nome_arquivo, pastas_existentes, sensibilidade):
    # Limpeza para comparação
    nome_limpo = re.sub(r'^Assistir\s+|\[.*?\]|\(.*?\)', '', nome_arquivo, flags=re.IGNORECASE).strip()
    nome_base = re.split(r'(?i)\s+(-|Episódio|Season|Online|S\d+|E\d+|\d+)', nome_limpo)[0].strip()

    if not pastas_existentes:
        return nome_base, 0

    melhor_match, score = process.extractOne(nome_base, pastas_existentes, scorer=fuzz.token_sort_ratio)
    
    if score >= sensibilidade:
        return melhor_match, score
    else:
        return nome_base, score

def mover_ou_copiar_arquivo(origem, destino_pasta, novo_nome, copiar=False, auto_rename=True):
    if not os.path.exists(destino_pasta):
        os.makedirs(destino_pasta)
    
    caminho_final = os.path.join(destino_pasta, novo_nome)
    
    # Handle conflicts
    if os.path.exists(caminho_final) and auto_rename:
        base, ext = os.path.splitext(novo_nome)
        counter = 1
        while os.path.exists(os.path.join(destino_pasta, f"{base}_{counter}{ext}")):
            counter += 1
        caminho_final = os.path.join(destino_pasta, f"{base}_{counter}{ext}")
    
    if copiar:
        shutil.copy2(origem, caminho_final)
    else:
        shutil.move(origem, caminho_final)
    
    return caminho_final