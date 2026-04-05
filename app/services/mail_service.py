import smtplib
import ssl
from email.message import EmailMessage
from flask import current_app

class MailService:
    @staticmethod
    def send_contact_email(
        name: str,
        email: str,
        phone: str,
        message: str,
        company: str = "",
        service_type: str = ""
    ) -> None:
        smtp_host = current_app.config["SMTP_HOST"]
        smtp_port = current_app.config["SMTP_PORT"]
        smtp_user = current_app.config["SMTP_USERNAME"]
        smtp_pass = current_app.config["SMTP_PASSWORD"]
        smtp_ssl = current_app.config["SMTP_USE_SSL"]

        mail_to = current_app.config["MAIL_TO"]
        mail_from = current_app.config["MAIL_FROM"]

        if not all([smtp_host, smtp_port, smtp_user, smtp_pass, mail_to, mail_from]):
            raise RuntimeError("Configuração SMTP incompleta.")

        msg = EmailMessage()
        msg["Subject"] = "Novo contato da landing page"
        msg["From"] = mail_from
        msg["To"] = mail_to
        msg["Reply-To"] = email

        safe_name = name.replace("\n", " ").replace("\r", " ")
        safe_email = email.replace("\n", " ").replace("\r", " ")
        safe_phone = phone.replace("\n", " ").replace("\r", " ")
        safe_company = company.replace("\n", " ").replace("\r", " ")
        safe_service = service_type.replace("\n", " ").replace("\r", " ")

        msg.set_content(
            f"""Novo lead recebido:

Nome: {safe_name}
E-mail: {safe_email}
Telefone: {safe_phone}
Empresa: {safe_company}
Tipo de Serviço: {safe_service}

Mensagem:
{message}
"""
        )

        context = ssl.create_default_context()

        if smtp_ssl:
            with smtplib.SMTP_SSL(
                smtp_host,
                smtp_port,
                context=context,
                timeout=15
            ) as server:
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        else:
            with smtplib.SMTP(smtp_host, smtp_port, timeout=15) as server:
                server.starttls(context=context)
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)