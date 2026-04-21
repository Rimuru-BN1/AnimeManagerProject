import re
import os

def extrair_numero_ep(nome):
    # Match patterns like Ep 01, Episode 05, E05, S01E05, 1x05, etc.
    match = re.search(r'(?i)(?:ep|episódio|ep\.|e)\s?(\d+)|(?<=\s)(\d+)(?=\s|\.)|(?:S\d+E)(\d+)|(\d+)x(\d+)', nome)
    if match:
        return match.group(1) or match.group(2) or match.group(3) or match.group(5) or match.group(4)
    return ""

def extrair_season_ep(nome):
    # Extract season and episode
    season_match = re.search(r'(?i)S(\d+)', nome)
    ep_match = re.search(r'(?i)E(\d+)', nome)
    season = season_match.group(1) if season_match else ""
    ep = ep_match.group(1) if ep_match else extrair_numero_ep(nome)
    return season, ep

def gerar_novo_nome(nome_original, nome_pasta, manter_original=False):
    if manter_original:
        return nome_original
    
    ext = os.path.splitext(nome_original)[1]
    season, ep = extrair_season_ep(nome_original)
    
    if season and ep:
        return f"{nome_pasta} - S{season}E{ep}{ext}"
    elif ep:
        return f"{nome_pasta} - Episódio {ep}{ext}"
    return f"{nome_pasta}{ext}"