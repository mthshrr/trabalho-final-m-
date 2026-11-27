from supabase import Client


class RegistroModel:
    def __init__(self, client: Client):
        self.client = client

    def listar(self) -> list[dict]:
        resp = self.client.table("registros").select("*").execute()
        registros = resp.data or []
        try:
            cats_resp = self.client.table("categorias").select("id, nome").execute()
            mapa_cats = {c["id"]: c["nome"] for c in (cats_resp.data or [])}
            for r in registros:
                cid = r.get("categoria_id")
                if cid in mapa_cats:
                    r["categorias"] = {"nome": mapa_cats[cid]}
        except Exception:
            pass
        return registros

    def criar(self, dados: dict) -> dict:
        resp = self.client.table("registros").insert(dados).execute()
        return resp.data[0] if resp.data else {}

    def atualizar(self, registro_id: str, dados: dict) -> dict:
        resp = (
            self.client.table("registros")
            .update(dados)
            .eq("id", registro_id)
            .execute()
        )
        return resp.data[0] if resp.data else {}

    def excluir(self, registro_id: str) -> None:
        self.client.table("registros").delete().eq("id", registro_id).execute()