import customtkinter as ctk
from tkinter import ttk
import csv
import os


class TabelaRegistros(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="white")

        # =========================
        # ESTILO DA TABELA
        # =========================

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#2C3E50",
            fieldbackground="white",
            borderwidth=0,
            rowheight=38,
            font=("Segoe UI", 11)
        )

        style.configure(
            "Treeview.Heading",
            background="#1E88E5",
            foreground="white",
            relief="flat",
            font=("Segoe UI", 11, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#D6EAF8")],
            foreground=[("selected", "black")]
        )

        style.map(
            "Treeview.Heading",
            background=[("active", "#1976D2")]
        )

        # =========================
        # TABELA
        # =========================

        colunas = (
            "data",
            "setor",
            "210",
            "110",
            "status"
        )

        self.tree = ttk.Treeview(
            self,
            columns=colunas,
            show="headings",
            height=12
        )

        # Cabeçalhos
        self.tree.heading("data", text="📅 Data")
        self.tree.heading("setor", text="🏢 Setor")
        self.tree.heading("210", text="210 ml")
        self.tree.heading("110", text="110 ml")
        self.tree.heading("status", text="Status")

        # Colunas
        self.tree.column("data", width=110, anchor="center")
        self.tree.column("setor", width=330)
        self.tree.column("210", width=90, anchor="center")
        self.tree.column("110", width=90, anchor="center")
        self.tree.column("status", width=170, anchor="center")

        # Cores das linhas
        self.tree.tag_configure("completo", background="#E8F5E9")
        self.tree.tag_configure("210", background="#E3F2FD")
        self.tree.tag_configure("110", background="#FFF8E1")

        self.tree.pack(fill="both", expand=True)

        self.carregar()

    def carregar(self):

        caminho = "./dados/consumo.csv"

        if not os.path.exists(caminho):
            return

        # Limpa a tabela
        for item in self.tree.get_children():
            self.tree.delete(item)

        with open(caminho, encoding="utf-8") as arquivo:
            registros = list(csv.DictReader(arquivo))

        # Mais recentes primeiro
        registros.reverse()

        # Exibe apenas os últimos 20 registros
        for registro in registros[:20]:

            copo210 = int(registro["copo_210"])
            copo110 = int(registro["copo_110"])

            if copo210 > 0 and copo110 > 0:
                status = "✅ Completo"
                tag = "completo"

            elif copo210 > 0:
                status = "🟦 Apenas 210"
                tag = "210"

            elif copo110 > 0:
                status = "🟨 Apenas 110"
                tag = "110"

            else:
                status = "-"
                tag = ""

            self.tree.insert(
                "",
                "end",
                values=(
                    registro["data"],
                    registro["setor"],
                    copo210,
                    copo110,
                    status
                ),
                tags=(tag,)
            )