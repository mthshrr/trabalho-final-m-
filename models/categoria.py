from supabase import Client


class CategoriaModel:
    def __init__(self, client: Client):
        self.client = client

    def listar(self) -> list[dict]:
        resp = self.client.table("categorias").select("*").order("nome").execute()
        return resp.data or []

    def criar(self, nome: str, descricao: str = "", user_id: str | None = None) -> dict:
        payloads = []
        if user_id:
            payloads.append({"nome": nome, "descricao": descricao, "user_id": user_id})
            payloads.append({"nome": nome, "user_id": user_id})
        payloads.append({"nome": nome, "descricao": descricao})
        payloads.append({"nome": nome})

        ultimo_erro = None
        for dados in payloads:
            try:
                resp = self.client.table("categorias").insert(dados).execute()
                return resp.data[0] if resp.data else dados
            except Exception as exc:
                ultimo_erro = exc
                continue
        raise ultimo_erro

    def atualizar(self, categoria_id: str, user_id: str, nome: str, descricao: str = "") -> dict:
        try:
            resp = (
                self.client.table("categorias")
                .update({"nome": nome, "descricao": descricao})
                .eq("id", categoria_id)
                .eq("user_id", user_id)
                .execute()
            )
            return resp.data[0] if resp.data else {}
        except Exception:
            resp = (
                self.client.table("categorias")
                .update({"nome": nome})
                .eq("id", categoria_id)
                .eq("user_id", user_id)
                .execute()
            )
            return resp.data[0] if resp.data else {}

    def excluir(self, categoria_id: str, user_id: str) -> None:
        (
            self.client.table("categorias")
            .delete()
            .eq("id", categoria_id)
            .eq("user_id", user_id)
            .execute()
        )