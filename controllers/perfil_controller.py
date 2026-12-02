from controllers.base import BaseController, traduzir_erro
from controllers.validacao import validar_texto
from models.perfil import PerfilModel


class PerfilController(BaseController):
    def __init__(self, sessao: dict):
        super().__init__(sessao)
        self.model = PerfilModel(sessao["client"])

    def obter_perfil(self) -> tuple[bool, dict | str]:
        try:
            user_id = self.exigir_login()
            email = self.sessao.get("email", "")
            perfil = self.model.buscar_por_id(user_id)
            if not perfil:
                nome_padrao = email.split("@")[0] if "@" in email else "Chef Sabor Terra"
                perfil = self.model.criar(user_id, email, nome_padrao)
            return True, perfil
        except PermissionError as exc:
            return False, str(exc)
        except Exception:
            return True, {
                "id": self.sessao.get("user_id"),
                "email": self.sessao.get("email", ""),
                "nome": "",
            }

    def atualizar_nome(self, nome: str) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            email = self.sessao.get("email", "")
            nome_limpo = validar_texto(nome, "Nome", minimo=2, maximo=80)
            atualizado = self.model.atualizar_nome(user_id, nome_limpo)
            if not atualizado:
                self.model.criar(user_id, email, nome_limpo)
            return True, "Perfil atualizado com sucesso!"
        except ValueError as exc:
            return False, str(exc)
        except Exception as exc:
            return False, traduzir_erro(exc)

    def excluir_perfil(self) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            self.model.excluir(user_id)
            return True, "Dados de perfil excluídos."
        except Exception as exc:
            return False, traduzir_erro(exc)