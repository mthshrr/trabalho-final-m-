from supabase import Client


class RegistroModel:
    def __init__(self, client: Client):
        self.client = client

    def listar(self) -> list[dict]:
        resp = self.client.table("registros").select("*").execute()
        registros = resp.data or []

        mapa_cats = {}
        try:
            cats_resp = self.client.table("categorias").select("id, nome").execute()
            mapa_cats = {c["id"]: c["nome"] for c in (cats_resp.data or [])}
        except Exception:
            pass

        mapa_perfis = {}
        try:
            perfis_resp = self.client.table("perfis").select("id, nome, email").execute()
            for p in (perfis_resp.data or []):
                nome_exibicao = (p.get("nome") or "").strip()
                if not nome_exibicao and p.get("email"):
                    nome_exibicao = p["email"].split("@")[0]
                mapa_perfis[p["id"]] = nome_exibicao or "Chef Sabor Terra"
        except Exception:
            pass

        for r in registros:
            cid = r.get("categoria_id")
            if cid in mapa_cats:
                r["categorias"] = {"nome": mapa_cats[cid]}
            uid = r.get("user_id")
            r["autor_nome"] = mapa_perfis.get(uid, "Chef da Comunidade")

        return registros

    def criar(self, dados: dict) -> dict:
        resp = self.client.table("registros").insert(dados).execute()
        return resp.data[0] if resp.data else {}

    def atualizar(self, registro_id: str, user_id: str, dados: dict) -> dict:
        resp = (
            self.client.table("registros")
            .update(dados)
            .eq("id", registro_id)
            .eq("user_id", user_id)
            .execute()
        )
        return resp.data[0] if resp.data else {}

    def excluir(self, registro_id: str, user_id: str) -> None:
        (
            self.client.table("registros")
            .delete()
            .eq("id", registro_id)
            .eq("user_id", user_id)
            .execute()
        )