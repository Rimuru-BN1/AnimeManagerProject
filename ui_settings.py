import customtkinter as ctk
from tkinter import messagebox
import config_manager as config

class SettingsWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Configurações")
        self.geometry("500x600")
        self.parent = parent

        self.cfg = config.load_config()
        self.create_widgets()

    def create_widgets(self):
        # Sensitivity
        sens_frame = ctk.CTkFrame(self)
        sens_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(sens_frame, text="Sensibilidade de Correspondência (%)").pack(pady=(10, 5))
        self.sens_slider = ctk.CTkSlider(sens_frame, from_=0, to=100, number_of_steps=100)
        self.sens_slider.set(self.cfg.get('sensitivity', 70))
        self.sens_slider.pack(pady=(0, 10))

        # File extensions
        ext_frame = ctk.CTkFrame(self)
        ext_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(ext_frame, text="Extensões de Arquivo (separadas por vírgula)").pack(pady=(10, 5))
        self.ext_entry = ctk.CTkEntry(ext_frame)
        self.ext_entry.insert(0, ', '.join(self.cfg.get('file_extensions', ['.mp4', '.mkv'])))
        self.ext_entry.pack(pady=(0, 10))

        # Min file size
        size_frame = ctk.CTkFrame(self)
        size_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(size_frame, text="Tamanho Mínimo de Arquivo (MB)").pack(pady=(10, 5))
        self.size_entry = ctk.CTkEntry(size_frame)
        self.size_entry.insert(0, str(self.cfg.get('min_file_size_mb', 50)))
        self.size_entry.pack(pady=(0, 10))

        # Theme
        theme_frame = ctk.CTkFrame(self)
        theme_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(theme_frame, text="Tema").pack(pady=(10, 5))
        self.theme_var = ctk.StringVar(value=self.cfg.get('theme', 'dark'))
        ctk.CTkRadioButton(theme_frame, text="Escuro", variable=self.theme_var, value="dark").pack(side="left", padx=10)
        ctk.CTkRadioButton(theme_frame, text="Claro", variable=self.theme_var, value="light").pack(side="left", padx=10)

        # Buttons
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(fill="x", padx=20, pady=(20, 20))

        ctk.CTkButton(btn_frame, text="Salvar", command=self.save_settings).pack(side="left", padx=(0, 10))
        ctk.CTkButton(btn_frame, text="Cancelar", command=self.destroy).pack(side="left")

    def save_settings(self):
        try:
            self.cfg['sensitivity'] = int(self.sens_slider.get())
            self.cfg['file_extensions'] = [ext.strip() for ext in self.ext_entry.get().split(',')]
            self.cfg['min_file_size_mb'] = int(self.size_entry.get())
            self.cfg['theme'] = self.theme_var.get()
            config.save_config(self.cfg)
            ctk.set_appearance_mode(self.cfg['theme'])
            self.parent.log.insert("end", "Configurações salvas.\n")
            self.destroy()
        except ValueError:
            messagebox.showerror("Erro", "Valores inválidos.")