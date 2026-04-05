from email_validator import validate_email, EmailNotValidError

def validate_contact_payload(data: dict):
    errors = {}

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    message = (data.get("message") or "").strip()

    # Honeypot
    website = (data.get("website") or "").strip()
    if website:
        errors["website"] = "Bot detectado."

    if not name or len(name) < 2 or len(name) > 100:
        errors["name"] = "Nome inválido."

    if not email:
        errors["email"] = "E-mail é obrigatório."
    else:
        try:
            validate_email(email, check_deliverability=False)
        except EmailNotValidError:
            errors["email"] = "E-mail inválido."

    if not phone or len(phone) < 8 or len(phone) > 30:
        errors["phone"] = "Telefone inválido."

    if not message or len(message) < 10 or len(message) > 3000:
        errors["message"] = "Mensagem deve ter entre 10 e 3000 caracteres."

    return errors