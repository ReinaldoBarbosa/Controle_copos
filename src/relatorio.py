import csv
from datetime import datetime, timedelta
from src.estoque import ler_estoque

def obter_periodo():
    hoje = datetime.now()

    if hoje.day >= 15:
        inicio = hoje.replace(day=15)
        fim = hoje
    else:
        mes_anterior = hoje.replace(day=1) - timedelta(days=1)
        inicio = mes_anterior.replace(day=15)
        fim = hoje
    return inicio, fim        

def gerar_relatorio():
    inicio, fim = obter_periodo()
    dias_com_registro = set()

    total_210 = 0
    total_110 = 0

    with open('./dados/consumo.csv', 'r', encoding='utf-8') as arquivo:
        reader = csv.DictReader(arquivo)

        for linha in reader:
            data = datetime.strptime(linha['data'], '%Y-%m-%d')

            if inicio <= data <= fim:
                total_210 += int(linha['copo_210'])
                total_110 += int(linha['copo_110'])

                dias_com_registro.add(data.date())

        qtd_dias = len(dias_com_registro)

        if qtd_dias > 0:
            media_210 = total_210 / qtd_dias
            media_110 = total_110 / qtd_dias
        else:
            media_210 = 0
            media_110 = 0
    print("\n📊 RELATÓRIO (15 → 15)")
    print(f"Período: {inicio.date()} até {fim.date()}")
    print(f"Total 210ml: {total_210}")
    print(f"Total 110ml: {total_110}")
    print(f"Media 210: {media_210}")
    print(f"Media 110: {media_110}")
    print(f"Dias com registro: {qtd_dias}")

def sugerir_compra():
    incio, fim = obter_periodo()

    total_210 = 0
    total_110 = 0
    dias = set()

    with open('./dados/consumo.csv', 'r', encoding='utf-8') as arquivo:
        reader = csv.DictReader(arquivo)

        for linha in reader:
            data = datetime.strptime(linha['data'], '%Y-%m-%d')

            if incio <= data <= fim:
                total_110 += int(linha["copo_110"])
                total_210 += int(linha["copo_210"])
                dias.add(data.date())

    qtd_dias = len(dias) 


    if qtd_dias == 0:
        print("⚠️ Sem dados suficientes para sugestão")
        return

    # 📊 médias
    media_210 = total_210 / qtd_dias
    media_110 = total_110 / qtd_dias

    # 📦 estoque atual
    estoque = ler_estoque()
    estoque_210 = estoque.get('210', 0)
    estoque_110 = estoque.get('110', 0)

    # 📅 previsão (30 dias)
    dias_previsao = 30

    necessidade_210 = (media_210 * dias_previsao) - estoque_210
    necessidade_110 = (media_110 * dias_previsao) - estoque_110

    # 🔒 margem de segurança (20%)
    necessidade_210 *= 1.2
    necessidade_110 *= 1.2

    # ❗ evitar negativo
    necessidade_210 = max(0, int(necessidade_210))
    necessidade_110 = max(0, int(necessidade_110))

    print("\n📦 SUGESTÃO DE COMPRA")
    print(f"\nConsumo médio:")
    print(f"210ml: {media_210:.2f}/dia")
    print(f"110ml: {media_110:.2f}/dia")

    print(f"\nEstoque atual:")
    print(f"210ml: {estoque_210}")
    print(f"110ml: {estoque_110}")

    print(f"\nSugestão para {dias_previsao} dias:")
    print(f"Comprar {necessidade_210} copos 210ml")
    print(f"Comprar {necessidade_110} copos 110ml")           

def gerar_html_relatorio(dados):
   return f"""
    <html>
    <body style="font-family: Arial; background-color: #f4f8fb; padding: 20px;">

        <div style="max-width: 650px; margin: auto; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.1);">

            <!-- HEADER -->
            <div style="background: #0d6efd; color: white; padding: 20px;">
                <h2 style="margin:0;">📊 Relatório de Consumo de Copos</h2>
                <p style="margin:5px 0 0 0;">Controle e otimização de insumos</p>
            </div>

            <!-- CONTEÚDO -->
            <div style="padding: 25px; color:#333;">

                <!-- SAUDAÇÃO -->
                <p>Prezada,</p>

                <p>
                    Segue abaixo o relatório atualizado de consumo de copos referente ao período 
                    <strong>{dados['inicio']}</strong> até <strong>{dados['fim']}</strong>.
                </p>

                <!-- RESUMO -->
                <h3 style="color:#0d6efd;">📌 Resumo Geral</h3>
                <ul>
                    <li>Total consumido (210ml): <strong>{dados['total_210']}</strong></li>
                    <li>Total consumido (110ml): <strong>{dados['total_110']}</strong></li>
                    <li>Média diária (210ml): {dados['media_210']:.2f}</li>
                    <li>Média diária (110ml): {dados['media_110']:.2f}</li>
                </ul>

                <!-- ESTOQUE -->
                <h3 style="color:#0d6efd;">📦 Situação do Estoque</h3>
                <ul>
                    <li>Estoque atual 210ml: <strong>{dados['estoque_210']}</strong></li>
                    <li>Estoque atual 110ml: <strong>{dados['estoque_110']}</strong></li>
                </ul>

                <!-- SUGESTÃO -->
                <h3 style="color:#0d6efd;">🛒 Sugestão de Reposição</h3>
                <p>
                    Com base no consumo médio e visando evitar faltas, recomenda-se:
                </p>

                <div style="background:#f1f6ff; padding:15px; border-left:5px solid #0d6efd; border-radius:5px;">
                    <strong>210ml:</strong> {dados['compra_210']} unidades<br>
                    <strong>110ml:</strong> {dados['compra_110']} unidades
                </div>

                <!-- INSIGHT AUTOMÁTICO -->
                <h3 style="color:#0d6efd;">📈 Análise</h3>
                <p>
                    O consumo médio indica uma necessidade contínua de reposição, sendo importante manter um controle periódico para evitar excessos ou faltas no estoque.
                </p>

                <!-- FECHAMENTO -->
                <p>
                    Fico à disposição para ajustes ou melhorias no controle.
                </p>

                <p>Atenciosamente,<br>
                <strong>Reinaldo Barbosa</strong><br>
                Controle de Insumos</p>

            </div>

            <!-- FOOTER -->
            <div style="background:#f0f0f0; padding:10px; text-align:center; font-size:12px; color:#666;">
                Sistema automatizado de controle de copos
            </div>

        </div>

    </body>
    </html>
    """
def gerar_dados_relatorio_completo():
    inicio, fim = obter_periodo()

    total_210 = 0
    total_110 = 0
    dias = set()

    # 📊 LER CONSUMO
    with open('./dados/consumo.csv', 'r', encoding='utf-8') as arquivo:
        reader = csv.DictReader(arquivo)

        for linha in reader:
            data = datetime.strptime(linha['data'], '%Y-%m-%d')

            if inicio <= data <= fim:
                total_210 += int(linha['copo_210'])
                total_110 += int(linha['copo_110'])
                dias.add(data.date())

    qtd_dias = len(dias)

    if qtd_dias == 0:
        print("⚠️ Sem dados suficientes para gerar relatório")
        return None

    # 📊 MÉDIAS
    media_210 = total_210 / qtd_dias
    media_110 = total_110 / qtd_dias

    # 📦 ESTOQUE
    estoque = ler_estoque()
    estoque_210 = estoque.get('210', 0)
    estoque_110 = estoque.get('110', 0)

    # 📅 PREVISÃO (30 dias)
    dias_previsao = 30

    necessidade_210 = (media_210 * dias_previsao) - estoque_210
    necessidade_110 = (media_110 * dias_previsao) - estoque_110

    # 🔒 MARGEM DE SEGURANÇA (20%)
    necessidade_210 *= 1.2
    necessidade_110 *= 1.2

    # ❗ EVITAR NEGATIVO
    necessidade_210 = max(0, int(necessidade_210))
    necessidade_110 = max(0, int(necessidade_110))

    # 📦 DADOS FINAIS
    dados = {
        "inicio": inicio.date(),
        "fim": fim.date(),

        "total_210": total_210,
        "total_110": total_110,

        "media_210": media_210,
        "media_110": media_110,

        "estoque_210": estoque_210,
        "estoque_110": estoque_110,

        "compra_210": necessidade_210,
        "compra_110": necessidade_110
    }

    return dados