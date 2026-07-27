import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from services.relatorio import gerar_html_relatorio
import win32com.client


def enviar_email_outlook(dados, destinatario):
    try:
        outlook = win32com.client.Dispatch("Outlook.Application")
        mail = outlook.CreateItem(0)

        html = gerar_html_relatorio(dados)

        mail.To = destinatario
        mail.Subject = "📊 Relatório de Consumo"
        mail.HTMLBody = html

        mail.Display()  # 🔥 abre o email (não envia direto)

        print("📧 Email aberto no Outlook!")

    except Exception as e:
        print("❌ Erro ao abrir Outlook:", e)