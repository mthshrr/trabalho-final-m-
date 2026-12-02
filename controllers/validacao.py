import re


def limpar_texto(valor: str | None) -> str:
    if valor is None:
        return ""
    return str(valor).strip()


def validar_texto(
    valor: str | None,
    campo: str,
    minimo: int = 1,
    maximo: int = 255,
    obrigatorio: bool = True,
) -> str:
    texto = limpar_texto(valor)
    if not texto:
        if obrigatorio:
            raise ValueError(f"O campo '{campo}' é obrigatório.")
        return ""
    if len(texto) < minimo:
        raise ValueError(f"O campo '{campo}' deve ter pelo menos {minimo} caractere(s).")
    if len(texto) > maximo:
        raise ValueError(f"O campo '{campo}' deve ter no máximo {maximo} caracteres.")
    return texto


def validar_email(valor: str | None) -> str:
    email = limpar_texto(valor).lower()
    if not email:
        raise ValueError("O campo 'E-mail' é obrigatório.")
    if len(email) > 254 or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise ValueError("Informe um endereço de e-mail válido.")
    return email


def validar_senha(valor: str | None) -> str:
    senha = "" if valor is None else str(valor)
    if len(senha) < 6:
        raise ValueError("A senha deve ter no mínimo 6 caracteres.")
    if len(senha) > 128:
        raise ValueError("A senha deve ter no máximo 128 caracteres.")
    return senha


def validar_inteiro_positivo(
    valor: str | int | None,
    campo: str,
    minimo: int = 1,
    maximo: int = 10000,
) -> int:
    texto = limpar_texto(str(valor) if valor is not None else "")
    if not texto or not texto.isdigit():
        raise ValueError(f"O campo '{campo}' deve ser um número inteiro válido.")
    numero = int(texto)
    if numero < minimo or numero > maximo:
        raise ValueError(f"O campo '{campo}' deve estar entre {minimo} e {maximo}.")
    return numero


def validar_url_opcional(valor: str | None) -> str:
    url = limpar_texto(valor)
    if not url:
        return ""
    if len(url) > 500:
        raise ValueError("URL da imagem muito longa (máximo 500 caracteres).")
    if not (url.startswith("http://") or url.startswith("https://") or url.startswith("/pratos/")):
        raise ValueError("Cole um link válido começando com http:// ou https:// (ou deixe em branco).")
    return url


def validar_uuid(valor: str | None, campo: str = "Identificador") -> str:
    uid = limpar_texto(valor)
    if not re.match(r"^[0-9a-fA-F-]{32,36}$", uid):
        raise ValueError(f"{campo} inválido.")
    return uid