import customtkinter as ctk


class ConfiguracoesView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        ctk.CTkLabel(
            self,
            text="Configurações",
            font=("Segoe UI", 28, "bold")
        ).pack(padx=30, pady=30)