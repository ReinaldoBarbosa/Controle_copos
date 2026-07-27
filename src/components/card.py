import customtkinter as ctk


class InfoCard(ctk.CTkFrame):

    def __init__(self, master, titulo, valor):

        super().__init__(
            master,
            width=260,
            height=180,
            corner_radius=15,
            fg_color="white"
        )

        self.pack_propagate(False)

        self.titulo = ctk.CTkLabel(
            self,
            text=titulo,
            font=("Segoe UI", 17, "bold")
        )
        self.titulo.pack(anchor="w", padx=20, pady=(18,5))

        self.valor = ctk.CTkLabel(
            self,
            text=valor,
            font=("Segoe UI", 30, "bold")
        )
        self.valor.pack()

        self.progress = ctk.CTkProgressBar(self)

        self.progress.pack(
            fill="x",
            padx=20,
            pady=(18,8)
        )

        self.status = ctk.CTkLabel(
            self,
            text="",
            font=("Segoe UI", 14, "bold")
        )

        self.status.pack()

    def atualizar(self, quantidade, capacidade):

        self.valor.configure(
            text=f"{quantidade:,} un.".replace(",", ".")
        )

        porcentagem = quantidade / capacidade

        if porcentagem > 1:
            porcentagem = 1

        self.progress.set(porcentagem)

        if quantidade == 0:

            self.progress.configure(progress_color="#7f8c8d")

            self.status.configure(
                text="⚫ Sem estoque",
                text_color="#7f8c8d"
            )

            self.configure(border_width=2,
                        border_color="#7f8c8d")

        elif porcentagem < 0.30:

            self.progress.configure(progress_color="#e74c3c")

            self.status.configure(
                text="🔴 Estoque Crítico",
                text_color="#e74c3c"
            )

            self.configure(border_width=2,
                        border_color="#e74c3c")

        elif porcentagem < 0.60:

            self.progress.configure(progress_color="#f39c12")

            self.status.configure(
                text="🟡 Atenção",
                text_color="#f39c12"
            )

            self.configure(border_width=2,
                        border_color="#f39c12")

        else:

            self.progress.configure(progress_color="#2ecc71")

            self.status.configure(
                text="🟢 Estoque Normal",
                text_color="#2ecc71"
            )

            self.configure(border_width=2,
                        border_color="#2ecc71")