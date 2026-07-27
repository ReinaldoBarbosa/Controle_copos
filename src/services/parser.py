import pandas as pd
import numpy as np
import csv
from datetime import date
import unicodedata

SETORES_CONFIG = {
    # Setores com os dois tipos de copos
    "copa fabrica": "ambos",
    "copa ct1a": "ambos",
    "copa ct2a": "ambos",
    "pc": "ambos",
    "ambulatorio": "ambos",
    "bsc": "ambos",
    "aruana": "ambos",

    # Setores so com o tipo de 210
    "iat": "210",
    "pal": "210",
    "vestiario": "210",
    "planners": "210",
    "recepcao": "210",
    "ti" : "210",

    # Setores so com o tipo 110
    "recebimento": "110",
    "ka": "110",
    "holding": "110",
    "restaurante": "110",
    "portaria": "110",
    "maquina nova": "110"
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
                registro['data'],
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
                elif tipo == "ambos":
                    copo_210 = valores
                    copo_110 = 0  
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