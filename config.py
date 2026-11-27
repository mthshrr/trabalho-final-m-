from dataclasses import dataclass
import os
from dotenv import load_dotenv


@dataclass(frozen=True)
class Configuracao:
    supabase_url: str
    supabase_key: str


def carregar_configuracao() -> Configuracao:
    load_dotenv()
    url = os.environ.get("SUPABASE_URL", "").strip()
    key = os.environ.get("SUPABASE_KEY", "").strip()

    if not url or not key:
        raise ValueError("Variáveis de ambiente do Supabase não configuradas.")

    if "service_role" in key.lower() or key.startswith("sb_secret"):
        raise ValueError("Chave SECRETA detectada em SUPABASE_KEY. Use apenas a Publishable/anon key.")

    return Configuracao(supabase_url=url, supabase_key=key)