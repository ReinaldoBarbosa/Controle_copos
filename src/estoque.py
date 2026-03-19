import csv
import os

def ler_estoque():
    caminho = './dados/estoque.csv'
    estoque = {
        '210': 0,
        '110': 0
    }

    if not os.path.exists(caminho):
        with open(caminho , 'w', newline='', encoding='utf-8') as arquivo:
            writer = csv.writer(arquivo)
            writer.writerow(['tipo', 'quantidade'])
            writer.writerow(['210', 0])
            writer.writerow(['110', 0])
        return estoque         
    
    with open(caminho, 'r', encoding='utf-8') as arquivo:
        reader = csv.DictReader(arquivo)

        for linha in reader:
            estoque[linha['tipo']] = int(linha['quantidade'])
    return estoque        


def atualizar_estoque(registros):
    estoque = ler_estoque()

    for registro in registros:
        estoque['210'] -= registro['copo_210']
        estoque['110'] -= registro['copo_110']

    return estoque    

def salvar_estoque(estoque):
    with open('./dados/estoque.csv', 'w', newline='' ,encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)

        writer.writerow(['tipo', 'quantidade'])

        for tipo,quantidade in estoque.items():
            writer.writerow([tipo,quantidade])

def add_estoque(qtd_210, qtd_110):
    estoque = ler_estoque()

    estoque['210'] += qtd_210
    estoque['110'] += qtd_110

    salvar_estoque(estoque)

    print("✅ Estoque atualizado com reposição!")     
