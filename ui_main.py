import shutil
import customtkinter as ctk
from tkinter import filedialog, messagebox, Toplevel, Scrollbar, Listbox, END
import os
import threading
import core_logic as core
import rename_logic as rename
import config_manager as config
from ui_settings import SettingsWindow
from ui_preview import PreviewWindow

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        cfg = config.load_config()
        ctk.set_appearance_mode(cfg.get('theme', 'dark'))
        ctk.set_default_color_theme("blue")
        self.title("Anime Manager Modular v4.0")
        self.geometry("900x700")

        self.diretorio = ""
        self.operations = []  # For undo

        # Create frames
        self.create_widgets()

    def create_widgets(self):
        # Main frame
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Title
        title_label = ctk.CTkLabel(main_frame, text="Anime Manager", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(pady=(20, 10))

        # Directory selection
        dir_frame = ctk.CTkFrame(main_frame)
        dir_frame.pack(fill="x", padx=20, pady=10)

        self.btn_path = ctk.CTkButton(dir_frame, text="Selecionar Pasta", command=self.select_dir, height=40)
        self.btn_path.pack(side="left", padx=(0, 10))

        self.lbl_path = ctk.CTkLabel(dir_frame, text="Nenhuma pasta selecionada", font=ctk.CTkFont(size=12))
        self.lbl_path.pack(side="left", fill="x", expand=True)

        # Options frame
        options_frame = ctk.CTkFrame(main_frame)
        options_frame.pack(fill="x", padx=20, pady=10)

        self.chk_copy = ctk.CTkCheckBox(options_frame, text="Copiar em vez de Mover")
        self.chk_copy.pack(side="left", padx=(0, 20))

        self.chk_recursive = ctk.CTkCheckBox(options_frame, text="Incluir subpastas")
        self.chk_recursive.pack(side="left", padx=(0, 20))

        # Buttons frame
        buttons_frame = ctk.CTkFrame(main_frame)
        buttons_frame.pack(fill="x", padx=20, pady=10)

        self.btn_preview = ctk.CTkButton(buttons_frame, text="Visualizar Mudanças", command=self.show_preview, fg_color="orange", height=40)
        self.btn_preview.pack(side="left", padx=(0, 10), fill="x", expand=True)

        self.btn_organize = ctk.CTkButton(buttons_frame, text="APENAS ORGANIZAR", fg_color="green", command=lambda: self.preview_changes(False), height=40)
        self.btn_organize.pack(side="left", padx=(0, 10), fill="x", expand=True)

        self.btn_smart = ctk.CTkButton(buttons_frame, text="ORGANIZAR + PADRONIZAR NOMES", fg_color="blue", command=lambda: self.preview_changes(True), height=40)
        self.btn_smart.pack(side="left", padx=(0, 10), fill="x", expand=True)

        # Progress bar
        progress_frame = ctk.CTkFrame(main_frame)
        progress_frame.pack(fill="x", padx=20, pady=10)

        self.progress = ctk.CTkProgressBar(progress_frame, width=600)
        self.progress.pack(pady=10)
        self.progress.set(0)

        # Control buttons
        control_frame = ctk.CTkFrame(main_frame)
        control_frame.pack(fill="x", padx=20, pady=10)

        self.btn_undo = ctk.CTkButton(control_frame, text="Desfazer Última Operação", command=self.undo_last, height=35)
        self.btn_undo.pack(side="left", padx=(0, 10), fill="x", expand=True)

        self.btn_clear_log = ctk.CTkButton(control_frame, text="Limpar Log", command=self.clear_log, height=35)
        self.btn_clear_log.pack(side="left", padx=(0, 10), fill="x", expand=True)

        self.btn_theme = ctk.CTkButton(control_frame, text="Alternar Tema", command=self.toggle_theme, height=35)
        self.btn_theme.pack(side="left", padx=(0, 10), fill="x", expand=True)

        self.btn_settings = ctk.CTkButton(control_frame, text="Configurações", command=self.open_settings, height=35)
        self.btn_settings.pack(side="left", padx=(0, 10), fill="x", expand=True)

        # Log
        log_frame = ctk.CTkFrame(main_frame)
        log_frame.pack(fill="both", expand=True, padx=20, pady=(10, 20))

        log_label = ctk.CTkLabel(log_frame, text="Log de Operações", font=ctk.CTkFont(size=14, weight="bold"))
        log_label.pack(pady=(10, 5))

        self.log = ctk.CTkTextbox(log_frame, wrap="word")
        self.log.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def select_dir(self):
        caminho = filedialog.askdirectory()
        if caminho:
            self.diretorio = caminho
            self.lbl_path.configure(text=f"Pasta: {caminho}")
            self.log.insert("end", f"Diretório selecionado: {caminho}\n")

    def show_preview(self):
        if not self.diretorio:
            messagebox.showwarning("Aviso", "Selecione uma pasta primeiro.")
            return
        PreviewWindow(self, self.diretorio, self.chk_copy.get(), self.chk_recursive.get())

    def preview_changes(self, rename_names):
        if not self.diretorio:
            messagebox.showwarning("Aviso", "Selecione uma pasta primeiro.")
            return
        self.progress.set(0)
        self.log.insert("end", "Iniciando operação...\n")
        thread = threading.Thread(target=self._do_operation, args=(rename_names,))
        thread.start()

    def _do_operation(self, rename_names):
        cfg = config.load_config()
        extensions = cfg['file_extensions']
        recursive = self.chk_recursive.get()
        min_size = cfg['min_file_size_mb'] * 1024 * 1024
        files = []
        if recursive:
            for root, dirs, filenames in os.walk(self.diretorio):
                for f in filenames:
                    if os.path.splitext(f)[1].lower() in extensions and os.path.getsize(os.path.join(root, f)) >= min_size:
                        files.append(os.path.join(root, f))
        else:
            for f in os.listdir(self.diretorio):
                path = os.path.join(self.diretorio, f)
                if os.path.isfile(path) and os.path.splitext(f)[1].lower() in extensions and os.path.getsize(path) >= min_size:
                    files.append(path)
        total = len(files)
        if total == 0:
            self.log.insert("end", "Nenhum arquivo encontrado.\n")
            return
        pastas_existentes = [d for d in os.listdir(self.diretorio) if os.path.isdir(os.path.join(self.diretorio, d))]
        operations = []
        for i, file_path in enumerate(files):
            nome_arquivo = os.path.basename(file_path)
            pasta_destino, score = core.buscar_melhor_pasta(nome_arquivo, pastas_existentes, cfg['sensitivity'])
            if rename_names:
                novo_nome = rename.gerar_novo_nome(nome_arquivo, pasta_destino)
            else:
                novo_nome = nome_arquivo
            final_path = core.mover_ou_copiar_arquivo(file_path, os.path.join(self.diretorio, pasta_destino), novo_nome, self.chk_copy.get(), cfg['auto_rename_conflicts'])
            operations.append((final_path, file_path, self.chk_copy.get()))
            self.progress.set((i+1)/total)
        self.operations = operations
        self.log.insert("end", f"Operação concluída. {total} arquivos processados.\n")

    def undo_last(self):
        if not self.operations:
            messagebox.showwarning("Aviso", "Nenhuma operação para desfazer.")
            return
        for final_path, origem, copiar in reversed(self.operations):
            try:
                if copiar:
                    os.remove(final_path)
                else:
                    shutil.move(final_path, origem)
                self.log.insert("end", f"Desfeito: {final_path} -> {origem}\n")
            except Exception as e:
                self.log.insert("end", f"Erro ao desfazer {final_path}: {str(e)}\n")
        self.operations = []
        messagebox.showinfo("Sucesso", "Última operação desfeita.")

    def clear_log(self):
        self.log.delete("1.0", END)

    def toggle_theme(self):
        cfg = config.load_config()
        current = cfg['theme']
        new_theme = 'light' if current == 'dark' else 'dark'
        cfg['theme'] = new_theme
        config.save_config(cfg)
        ctk.set_appearance_mode(new_theme)
        self.log.insert("end", f"Tema alterado para {new_theme}.\n")

    def open_settings(self):
        SettingsWindow(self)