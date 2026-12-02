from supabase import Client


class ComentarioModel:
    def __init__(self, client: Client):
        self.client = client

    def listar(self) -> list[dict]:
        resp = (
            self.client.table("comentarios")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )
        return resp.data or []

    def criar(self, dados: dict) -> dict:
        resp = self.client.table("comentarios").insert(dados).execute()
        return resp.data[0] if resp.data else dados

    def excluir(self, comentario_id: str, user_id: str) -> None:
        (
            self.client.table("comentarios")
            .delete()
            .eq("id", comentario_id)
            .eq("user_id", user_id)
            .execute()
        )