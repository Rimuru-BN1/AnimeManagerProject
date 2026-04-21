import customtkinter as ctk
from tkinter import Scrollbar, Listbox, END
import os
import core_logic as core
import rename_logic as rename
import config_manager as config

class PreviewWindow(ctk.CTkToplevel):
    def __init__(self, parent, directory, copy_mode, recursive):
        super().__init__(parent)
        self.title("Visualizar Mudanças")
        self.geometry("800x600")
        self.parent = parent
        self.directory = directory
        self.copy_mode = copy_mode
        self.recursive = recursive

        self.create_widgets()
        self.load_preview()

    def create_widgets(self):
        # Listbox for changes
        list_frame = ctk.CTkFrame(self)
        list_frame.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(list_frame, text="Mudanças Planejadas", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(10, 10))

        self.listbox = Listbox(list_frame, selectmode="extended", font=("Arial", 10))
        scrollbar = Scrollbar(list_frame, orient="vertical", command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scrollbar.set)

        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Buttons
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(fill="x", padx=20, pady=(0, 20))

        ctk.CTkButton(btn_frame, text="Aplicar Mudanças", command=self.apply_changes).pack(side="left", padx=(0, 10))
        ctk.CTkButton(btn_frame, text="Fechar", command=self.destroy).pack(side="right")

    def load_preview(self):
        cfg = config.load_config()
        extensions = cfg['file_extensions']
        min_size = cfg['min_file_size_mb'] * 1024 * 1024
        files = []
        if self.recursive:
            for root, dirs, filenames in os.walk(self.directory):
                for f in filenames:
                    if os.path.splitext(f)[1].lower() in extensions and os.path.getsize(os.path.join(root, f)) >= min_size:
                        files.append(os.path.join(root, f))
        else:
            for f in os.listdir(self.directory):
                path = os.path.join(self.directory, f)
                if os.path.isfile(path) and os.path.splitext(f)[1].lower() in extensions and os.path.getsize(path) >= min_size:
                    files.append(path)

        pastas_existentes = [d for d in os.listdir(self.directory) if os.path.isdir(os.path.join(self.directory, d))]

        self.changes = []
        for file_path in files:
            nome_arquivo = os.path.basename(file_path)
            pasta_destino, score = core.buscar_melhor_pasta(nome_arquivo, pastas_existentes, cfg['sensitivity'])
            novo_nome = rename.gerar_novo_nome(nome_arquivo, pasta_destino)
            destino = os.path.join(self.directory, pasta_destino, novo_nome)
            self.changes.append((file_path, destino))
            self.listbox.insert(END, f"{nome_arquivo} -> {pasta_destino}/{novo_nome}")

    def apply_changes(self):
        # Apply the changes
        operations = []
        for origem, destino in self.changes:
            try:
                core.mover_ou_copiar_arquivo(origem, os.path.dirname(destino), os.path.basename(destino), self.copy_mode, config.load_config()['auto_rename_conflicts'])
                operations.append((destino, origem, self.copy_mode))
                self.parent.log.insert("end", f"Movido: {origem} -> {destino}\n")
            except Exception as e:
                self.parent.log.insert("end", f"Erro: {str(e)}\n")
        self.parent.operations = operations
        self.destroy()