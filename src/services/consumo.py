from datetime import datetime
from services.parser import parse_linha, salvar_consumo, normalizar_texto

def registrar_consumo(linhas, modo, data):
    registros = []

    for linha in linhas:
        dados = parse_linha(linha, modo)


        if data is None or data == "":
            data_nova = datetime.now().strftime('%Y-%m-%d')
        else:
            data_nova = datetime.strptime(data, "%d/%m/%Y").strftime("%Y-%m-%d")

        if dados:
            registro = {

                'data' : data_nova,
                # 'data': datetime.now().strftime('%Y-%m-%d'),
                **dados
            }

            registros.append(registro)
        else:
            print(f"❌ Erro na linha: {linha}")

    if registros:
        salvar_consumo(registros)
        print("✅ Consumo salvo com sucesso!")
    else:
        print("⚠️ Nenhum registro válido encontrado")

    return registros