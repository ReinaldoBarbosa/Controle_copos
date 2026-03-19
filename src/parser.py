import pandas as pd
import numpy as np
import csv
from datetime import date
import unicodedata

SETORES_CONFIG = {
    "iat": "210",
    "pal": "210",
    "recebimento": "110",
    "vestiario": "210",
    "ka": "110",
    "planners": "210",
    "holding": "110",
    "recepcao": "210",
    "restaurante": "110"
}


def ler_registro():

    regsitros = []

    with open('./registros/registro.txt', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            linha = linha.strip()

            if not linha:
                continue
           
            try:
                setor, valores = linha.split('-')

                if '/' in valores :
                    partes = valores.split('/')

                    copo_210 = int(partes[0])
                    copo_110 = int(partes[1]) if len(partes) > 1 else 0
                else:
                    copo_210 = int(valores)
                    copo_110 = 0

                regsitros.append({
                    "setor": setor,
                    "copo_210": int(copo_210),
                    "copo_110": int(copo_110),
                })  

            except ValueError:
                print(f"Erro ao processar linha: {linha}")


    return regsitros

def salvar_consumo(regsitros):
    caminho = './dados/consumo.csv'
    data = date.today()

    with open(caminho, 'a', newline='' ,encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)

        arquivo_vazio = arquivo.tell() == 0;

        if arquivo_vazio:
            writer.writerow(['data', 'setor', 'copo_210', 'copo_110', 'quantidade_total'])  

        if not regsitros:
            return[]

        for registro in regsitros:
            total = registro['copo_210'] + registro['copo_110']

            writer.writerow([
                data,
                registro['setor'],
                registro['copo_210'],
                registro['copo_110'],
                total,
            ])

def parse_linha(linha, modo):

    MODO_SO_210 = modo == 's'

    try:
        setor, valores = linha.split('-', 1)
        setor = setor.strip()
        valores = valores.strip().replace(" ","")

        setor_normalizado = normalizar_texto(setor)

        if '/' in valores:
            partes = valores.split('/')

            if len(partes) != 2:
                print(f"❌ Formato inválido: {linha}")
                return None

            copo_210, copo_110 = partes
        else:
            if MODO_SO_210:
                copo_210 = valores
                copo_110 = 0
            else:
                tipo = SETORES_CONFIG.get(setor_normalizado)

                if tipo == "210":
                    copo_210 = valores
                    copo_110 = 0
                elif tipo == "110":
                    copo_210 = 0
                    copo_110 = valores
                else:
                    print(f"⚠️ Setor '{setor}' não configurado!")
                    return None      
            

        return {
            'setor': setor,
            'copo_210': int(copo_210),
            'copo_110': int(copo_110)
        }

    except:
        return None

def normalizar_texto(texto):
    texto = texto.lower().strip()

    texto = unicodedata.normalize("NFD", texto)
    texto = ''.join(c for c in texto if unicodedata.category(c) != "Mn")

    return texto