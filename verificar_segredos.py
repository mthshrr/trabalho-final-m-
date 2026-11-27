from pathlib import Path
import sys

PADROES_PROIBIDOS = ["sb_secret", "service_role", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"]
IGNORAR = {".env", ".git", "venv", ".venv", "__pycache__", "verificar_segredos.py"}


def main():
    raiz = Path(".")
    problemas = []

    gitignore = raiz / ".gitignore"
    if not gitignore.exists() or ".env" not in gitignore.read_text(encoding="utf-8", errors="ignore"):
        problemas.append("Aviso: .env não está listado no .gitignore")

    for caminho in raiz.rglob("*"):
        if any(parte in IGNORAR for parte in caminho.parts) or not caminho.is_file():
            continue
        conteudo = caminho.read_text(encoding="utf-8", errors="ignore")
        for padrao in PADROES_PROIBIDOS:
            if padrao in conteudo:
                problemas.append(f"Possível segredo encontrado em {caminho}: {padrao}")

    if problemas:
        for p in problemas:
            print(p)
        sys.exit(1)

    print("OK")


if __name__ == "__main__":
    main()