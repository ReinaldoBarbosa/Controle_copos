import customtkinter as ctk
from datetime import datetime

from src.components.card import InfoCard
from src.components.tabela_registros import TabelaRegistros

from src.services.estoque import ler_estoque
from src.services.relatorio import gerar_dados_relatorio_completo



class Dashboard(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#F4F7FB")

        # =========================
        # CABEÇALHO
        # =========================

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(25, 15))

        titulo = ctk.CTkLabel(
            header,
            text="Dashboard",
            font=("Segoe UI", 30, "bold")
        )
        titulo.pack(side="left")

        data = ctk.CTkLabel(
            header,
            text=datetime.now().strftime("%d/%m/%Y"),
            font=("Segoe UI", 16)
        )
        data.pack(side="right")

        # =========================
        # CARDS
        # =========================

        cards = ctk.CTkFrame(self, fg_color="transparent")
        cards.pack(fill="x", padx=30)

        self.card210 = InfoCard(cards, "📦 Copo 210 ml", "0")
        self.card210.pack(side="left", padx=(0, 15))

        self.card110 = InfoCard(cards, "📦 Copo 110 ml", "0")
        self.card110.pack(side="left", padx=15)

        self.cardConsumo = InfoCard(cards, "📊 Consumo", "0")
        self.cardConsumo.pack(side="left", padx=15)

        # =========================
        # PAINEL DE ALERTAS
        # =========================

        alertas = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=15
        )

        alertas.pack(
            fill="x",
            padx=30,
            pady=(25, 15)
        )

        ctk.CTkLabel(
            alertas,
            text="🚨 Alertas",
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 10))

        self.alerta = ctk.CTkLabel(
            alertas,
            text="Carregando...",
            justify="left",
            anchor="w",
            font=("Segoe UI", 15)
        )

        self.alerta.pack(fill="x", padx=20, pady=(0, 15))

        # =========================
        # TABELA (próxima etapa)
        # =========================

        tabela = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=15
        )

        tabela.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0,30)
        )

        ctk.CTkLabel(
            tabela,
            text="Últimos registros",
            font=("Segoe UI",20,"bold")
        ).pack(anchor="w", padx=20, pady=(20,10))

        self.tabela = TabelaRegistros(tabela)

        self.tabela.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0,20)
        )

        # Carrega os dados
        self.carregar_dashboard()

    def carregar_dashboard(self):

        estoque = ler_estoque()
        dados = gerar_dados_relatorio_completo()

        print("ESTOQUE:", estoque)
        print("RELATÓRIO:", dados)

        # =========================
        # CARDS
        # =========================

        self.card210.atualizar(
            estoque.get("210", 0),
            15000
        )

        self.card110.atualizar(
            estoque.get("110", 0),
            5000
        )

        if dados:
            total = dados["total_210"] + dados["total_110"]

            # Capacidade apenas para preencher a barra.
            self.cardConsumo.atualizar(
                total,
                10000
            )

        # =========================
        # ALERTAS
        # =========================

        mensagens = []

        estoque210 = estoque.get("210", 0)
        estoque110 = estoque.get("110", 0)

        if estoque210 == 0:
            mensagens.append("⚫ Copo 210 ml sem estoque.")

        elif estoque210 < 3000:
            mensagens.append("🔴 Estoque de copos 210 ml está crítico.")

        if estoque110 == 0:
            mensagens.append("⚫ Copo 110 ml sem estoque.")

        elif estoque110 < 1000:
            mensagens.append("🔴 Estoque de copos 110 ml está crítico.")

        if dados:

            if dados["compra_210"] > 0:
                mensagens.append(
                    f"🛒 Comprar aproximadamente {dados['compra_210']:,} copos de 210 ml.".replace(",", ".")
                )

            if dados["compra_110"] > 0:
                mensagens.append(
                    f"🛒 Comprar aproximadamente {dados['compra_110']:,} copos de 110 ml.".replace(",", ".")
                )

        if mensagens:
            self.alerta.configure(
                text="\n".join(mensagens)
            )
        else:
            self.alerta.configure(
                text="🟢 Nenhum alerta encontrado."
            )