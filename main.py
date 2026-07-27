import customtkinter as ctk

from src.components.sidebar import Sidebar

from src.views.dashboard import Dashboard
from src.views.consumo_view import ConsumoView
from src.views.estoque_view import EstoqueView
from src.views.relatorio_view import RelatorioView
from src.views.configuracoes_view import ConfiguracoesView


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Controle Inteligente de Copos")
        self.geometry("1400x800")

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.sidebar = Sidebar(self)
        self.sidebar.pack(side="left", fill="y")

        self.container = ctk.CTkFrame(
            self,
            fg_color="#F4F7FB"
        )

        self.container.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.frames = {}

        self.frames["dashboard"] = Dashboard(self.container)
        self.frames["consumo"] = ConsumoView(self.container)
        self.frames["estoque"] = EstoqueView(self.container)
        self.frames["relatorios"] = RelatorioView(self.container)
        self.frames["config"] = ConfiguracoesView(self.container)

        self.trocar_tela("dashboard")

    def trocar_tela(self, nome):

        for frame in self.frames.values():
            frame.pack_forget()

        self.frames[nome].pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()