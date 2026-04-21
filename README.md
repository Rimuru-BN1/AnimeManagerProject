# 🎌 Anime Manager Modular v4.0

Um organizador de arquivos inteligente para fãs de anime, desenvolvido em Python. O app identifica episódios e move arquivos para as pastas corretas usando lógica de comparação por similaridade (Fuzzy Search).

## 🚀 Funcionalidades
- **Organização Inteligente:** Move arquivos para pastas existentes com base no nome do anime.
- **Padronização:** Renomeia arquivos para um formato limpo (Ex: `Nome - Episódio 01.mp4`).
- **Sistema de Log:** Acompanhe cada movimentação em tempo real na interface.
- **Customização:** Ajuste a sensibilidade de busca e extensões suportadas via `config.json`.

## 🛠️ Como rodar (Desenvolvedor)
1. Clone o repositório.
2. Instale as dependências:
   ```bash
   pip install customtkinter thefuzz python-Levenshtein