from datetime import datetime
from src.parser import parse_linha, salvar_consumo, normalizar_texto

def registrar_consumo(linhas, modo):
    registros = []

    for linha in linhas:
        dados = parse_linha(linha, modo)

        if dados:
            registro = {
                'data': datetime.now().strftime('%Y-%m-%d'),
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