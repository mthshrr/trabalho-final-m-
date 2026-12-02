from supabase import Client


class PerfilModel:
    def __init__(self, client: Client):
        self.client = client

    def buscar_por_id(self, user_id: str) -> dict | None:
        resp = self.client.table("perfis").select("*").eq("id", user_id).execute()
        return resp.data[0] if resp.data else None

    def criar(self, user_id: str, email: str, nome: str) -> dict:
        dados = {"id": user_id, "email": email, "nome": nome}
        resp = self.client.table("perfis").insert(dados).execute()
        return resp.data[0] if resp.data else dados

    def atualizar_nome(self, user_id: str, nome: str) -> dict:
        resp = self.client.table("perfis").update({"nome": nome}).eq("id", user_id).execute()
        return resp.data[0] if resp.data else {}

    def excluir(self, user_id: str) -> None:
        self.client.table("perfis").delete().eq("id", user_id).execute()