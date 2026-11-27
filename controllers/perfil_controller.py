from models.perfil import PerfilModel


class PerfilController:
    def __init__(self, sessao: dict):
        self.sessao = sessao
        self.model = PerfilModel(sessao["client"])

    def obter_perfil(self) -> tuple[bool, dict | str]:
        user_id = self.sessao.get("user_id")
        email = self.sessao.get("email", "")
        if not user_id:
            return False, "Sessão inválida. Faça login novamente."
        try:
            perfil = self.model.buscar_por_id(user_id)
            if not perfil:
                nome_padrao = email.split("@")[0] if "@" in email else "Chef Sabor Terra"
                resp = (
                    self.sessao["client"]
                    .table("perfis")
                    .insert({"id": user_id, "email": email, "nome": nome_padrao})
                    .execute()
                )
                perfil = resp.data[0] if resp.data else {"id": user_id, "email": email, "nome": nome_padrao}
            return True, perfil
        except Exception as exc:
            print(f"Erro ao carregar perfil: {exc}")
            return True, {"id": user_id, "email": email, "nome": ""}

    def atualizar_nome(self, nome: str) -> tuple[bool, str]:
        user_id = self.sessao.get("user_id")
        email = self.sessao.get("email", "")
        nome_limpo = (nome or "").strip()

        if not user_id:
            return False, "Sessão expirada. Faça login novamente."
        if len(nome_limpo) < 2 or len(nome_limpo) > 80:
            return False, "Informe um nome entre 2 e 80 caracteres."

        try:
            client = self.sessao["client"]
            resp = (
                client.table("perfis")
                .update({"nome": nome_limpo})
                .eq("id", user_id)
                .execute()
            )
            if not resp.data:
                client.table("perfis").insert({
                    "id": user_id,
                    "email": email,
                    "nome": nome_limpo,
                }).execute()
            return True, "Perfil atualizado com sucesso!"
        except Exception as exc:
            print(f"Erro ao atualizar perfil: {exc}")
            return False, "Não foi possível atualizar o perfil no momento."

    def excluir_perfil(self) -> tuple[bool, str]:
        user_id = self.sessao.get("user_id")
        if not user_id:
            return False, "Sessão expirada. Faça login novamente."
        try:
            self.model.excluir(user_id)
            return True, "Dados de perfil excluídos."
        except Exception as exc:
            print(f"Erro ao excluir perfil: {exc}")
            return False, "Não foi possível excluir o perfil no momento."