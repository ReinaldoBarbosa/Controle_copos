from services.relatorio import gerar_dados_relatorio_completo
from services.email_service import enviar_email_outlook


dados = gerar_dados_relatorio_completo()

if dados:
    enviar_email_outlook(dados, "gestora@empresa.com")