from supabase import Client, create_client


def criar_cliente_supabase(cfg) -> Client:
    url = cfg.supabase_url if hasattr(cfg, "supabase_url") else cfg["supabase_url"]
    key = cfg.supabase_key if hasattr(cfg, "supabase_key") else cfg["supabase_key"]
    return create_client(url, key)