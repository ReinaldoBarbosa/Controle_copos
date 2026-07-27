import customtkinter as ctk


class ConsumoView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#F4F7FB")

        titulo = ctk.CTkLabel(
            self,
            text="Registrar Consumo",
            font=("Segoe UI", 30, "bold")
        )

        titulo.pack(anchor="nw", padx=30, pady=30)


        