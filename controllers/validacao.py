import re
import uuid


def limpar_texto(valor: str | None) -> str:
    if not isinstance(valor, str):
        return ""
    limpo = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", valor)
    return limpo.strip()


def validar_texto(valor: str | None, campo: str, minimo: int = 2, maximo: int = 100) -> str:
    texto = limpar_texto(valor)
    if len(texto) < minimo:
        raise ValueError(f"{campo} deve ter pelo menos {minimo} caracteres.")
    if len(texto) > maximo:
        raise ValueError(f"{campo} excede o limite de {maximo} caracteres.")
    return texto


def validar_uuid(valor: str | None, campo: str = "Identificador") -> str:
    if not valor or not isinstance(valor, str):
        raise ValueError(f"{campo} inválido.")
    try:
        return str(uuid.UUID(valor))
    except ValueError:
        raise ValueError(f"{campo} inválido.")


def validar_inteiro_positivo(valor: str | int | None, campo: str, minimo: int = 1, maximo: int = 1440) -> int:
    try:
        num = int(str(valor).strip())
    except (ValueError, TypeError):
        raise ValueError(f"{campo} deve ser um número inteiro válido.")
    if num < minimo or num > maximo:
        raise ValueError(f"{campo} deve estar entre {minimo} e {maximo}.")
    return num


def validar_url_opcional(valor: str | None) -> str:
    url = limpar_texto(valor)
    if not url:
        return ""
    if len(url) > 500:
        raise ValueError("URL da imagem muito longa (máximo 500 caracteres).")
    if not (url.startswith("http://") or url.startswith("https://") or url.startswith("/pratos/")):
        raise ValueError("A URL da imagem deve começar com http:// ou https://")
    return url


def validar_email(email: str | None) -> str:
    e = limpar_texto(email).lower()
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", e) or len(e) > 120:
        raise ValueError("Informe um e-mail válido.")
    return e