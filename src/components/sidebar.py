import customtkinter as ctk


class Sidebar(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(
            master,
            width=240,
            fg_color="#1E3A8A",
            corner_radius=0
        )

        self.pack_propagate(False)

        titulo = ctk.CTkLabel(
            self,
            text="🥤\nControle\nCopos",
            font=("Segoe UI", 24, "bold"),
            text_color="white"
        )

        titulo.pack(pady=(30, 40))

        self.botoes = {}

        opcoes = [
            ("🏠 Dashboard", "dashboard"),
            ("📥 Consumo", "consumo"),
            ("📦 Estoque", "estoque"),
            ("📊 Relatórios", "relatorios"),
            ("📧 Email", "email"),
            ("⚙ Configurações", "config")
        ]

        for texto, nome in opcoes:

            btn = ctk.CTkButton(
                self,
                text=texto,
                height=45,
                corner_radius=10,
                fg_color="transparent",
                hover_color="#2563EB",
                anchor="w",
                command=lambda n=nome: master.trocar_tela(n)
            )

            btn.pack(fill="x", padx=15, pady=6)

            self.botoes[nome] = btn