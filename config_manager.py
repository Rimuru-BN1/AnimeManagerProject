import json
import os
import sys

# Detecta se o app está rodando como um executável (.exe) ou script (.py)
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CONFIG_FILE = os.path.join(BASE_DIR, 'config.json')

DEFAULT_CONFIG = {
    'sensitivity': 70,
    'file_extensions': ['.mp4', '.mkv', '.ts', '.avi', '.flv'],
    'recursive': False,
    'min_file_size_mb': 50,
    'theme': 'dark',  # 'dark' or 'light'
    'copy_instead_of_move': False,
    'auto_rename_conflicts': True
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return DEFAULT_CONFIG.copy()

def save_config(config):
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=4)

config = load_config()