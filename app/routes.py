from flask import Blueprint, jsonify, request
from smtplib import SMTPException
from .services.mail_service import MailService
from .utils.validators import validate_contact_payload
from . import limiter

bp = Blueprint("main", __name__)

@bp.get("/")
def health():
    return jsonify({
        "status": "ok",
        "message": "API de contato online"
    }), 200


@bp.post("/api/contact")
@limiter.limit("5 per minute")
def contact():
    if not request.is_json:
        return jsonify({"error": "Content-Type deve ser application/json"}), 415

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "JSON inválido"}), 400

    errors = validate_contact_payload(data)
    if errors:
        return jsonify({
            "error": "Dados inválidos",
            "fields": errors
        }), 400

    try:
        MailService.send_contact_email(
            name=data["name"].strip(),
            email=data["email"].strip(),
            phone=(data.get("phone") or "").strip(),
            company=(data.get("company") or "").strip(),
            service_type=(data.get("serviceType") or "").strip(),
            message=data["message"].strip()
        )

        return jsonify({
            "success": True,
            "message": "Mensagem enviada com sucesso."
        }), 200

    except SMTPException:
        return jsonify({
            "error": "Falha ao enviar e-mail."
        }), 502

    except Exception:
        return jsonify({
            "error": "Erro interno do servidor."
        }), 500