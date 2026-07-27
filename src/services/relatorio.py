import csv
from datetime import datetime, timedelta
from src.services.estoque import ler_estoque


def obter_periodo():
    hoje = datetime.now()

    if hoje.day >= 15:
       
        mes_passado = hoje.replace(day=1) - timedelta(days=1)

            # 🔥 define início como dia 15 do mês passado
        inicio = mes_passado.replace(day=15)

        fim = hoje

    else:
        mes_anterior = hoje.replace(day=1) - timedelta(days=1)
        inicio = mes_anterior.replace(day=15)
        fim = hoje

    return inicio, fim


# 🔥 FUNÇÃO PRINCIPAL (BASE DE TUDO)
def gerar_dados_relatorio_completo():
    try:
        inicio, fim = obter_periodo()

        total_210 = 0
        total_110 = 0
        dias = set()

        with open('./dados/consumo.csv', 'r', encoding='utf-8') as arquivo:
            reader = csv.DictReader(arquivo)

            for linha in reader:
                try:
                    data = datetime.strptime(linha['data'], '%Y-%m-%d')

                    if inicio <= data <= fim:
                        total_210 += int(linha.get('copo_210', 0))
                        total_110 += int(linha.get('copo_110', 0))
                        dias.add(data.date())

                except:
                    continue  # ignora linhas inválidas

        qtd_dias = len(dias)

        if qtd_dias == 0:
            print("⚠️ Sem dados suficientes para gerar relatório")
            return None

        # 📊 MÉDIAS
        media_210 = total_210 / qtd_dias
        media_110 = total_110 / qtd_dias

        # 📦 ESTOQUE
        estoque = ler_estoque()
        estoque_210 = int(estoque.get('210', 0))
        estoque_110 = int(estoque.get('110', 0))

        # 📅 PREVISÃO
        dias_previsao = 30

        necessidade_210 = max(0, int((media_210 * dias_previsao - estoque_210) * 1.2))
        necessidade_110 = max(0, int((media_110 * dias_previsao - estoque_110) * 1.2))

        return {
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

    except FileNotFoundError:
        print("❌ Arquivo consumo.csv não encontrado!")
        return None


# 📄 HTML PROFISSIONAL
def gerar_html_relatorio(dados):
    return f"""
    <html>
    <body style="font-family: Arial; background-color: #f4f8fb; padding: 20px;">

        <div style="max-width: 650px; margin: auto; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.1);">

            <div style="background: #0d6efd; color: white; padding: 20px;">
                <h2>📊 Relatório de Consumo de Copos</h2>
            </div>

            <div style="padding: 25px;">

                <p>Prezada,</p>

                <p>
                    Segue o relatório do período <strong>{dados['inicio']}</strong> até <strong>{dados['fim']}</strong>.
                </p>

                <h3 style="color:#0d6efd;">📌 Resumo</h3>
                <ul>
                    <li>210ml: <strong>{dados['total_210']}</strong></li>
                    <li>110ml: <strong>{dados['total_110']}</strong></li>
                </ul>

                <h3 style="color:#0d6efd;">📊 Média diária</h3>
                <p>210ml: {dados['media_210']:.2f} | 110ml: {dados['media_110']:.2f}</p>

                <h3 style="color:#0d6efd;">📦 Estoque</h3>
                <p>210ml: {dados['estoque_210']} | 110ml: {dados['estoque_110']}</p>

                <h3 style="color:#0d6efd;">🛒 Sugestão de compra</h3>
                <p>
                    210ml: <strong>{dados['compra_210']}</strong><br>
                    110ml: <strong>{dados['compra_110']}</strong>
                </p>

                <p>Atenciosamente,<br><strong>Reinaldo Barbosa</strong></p>

            </div>
        </div>

    </body>
    </html>
    """