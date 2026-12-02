from controllers.base import BaseController, traduzir_erro
from controllers.validacao import limpar_texto, validar_email, validar_texto, validar_uuid
from models.comentario import ComentarioModel


class ComentarioController(BaseController):
    def __init__(self, sessao: dict):
        super().__init__(sessao)
        self.model = ComentarioModel(sessao["client"])

    def listar(self) -> tuple[bool, list[dict] | str]:
        try:
            self.exigir_login()
            return True, self.model.listar()
        except Exception as exc:
            return False, traduzir_erro(exc)

    def criar(self, nome: str, email: str, assunto: str, mensagem: str) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            nome_limpo = validar_texto(nome, "Nome", minimo=2, maximo=80)
            email_limpo = validar_email(email) if (email or "").strip() else self.sessao.get("email", "")
            assunto_limpo = limpar_texto(assunto)[:100] or "Opinião Geral"
            msg_limpa = validar_texto(mensagem, "Mensagem / Opinião", minimo=3, maximo=1000)

            self.model.criar({
                "user_id": user_id,
                "nome": nome_limpo,
                "email": email_limpo,
                "assunto": assunto_limpo,
                "mensagem": msg_limpa,
            })
            return True, "Obrigado! Sua opinião foi publicada com sucesso."
        except ValueError as exc:
            return False, str(exc)
        except Exception as exc:
            return False, traduzir_erro(exc)

    def excluir(self, comentario_id: str) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            cid = validar_uuid(comentario_id, "Comentário")
            self.model.excluir(cid, user_id)
            return True, "Comentário removido."
        except ValueError as exc:
            return False, str(exc)
        except Exception as exc:
            return False, traduzir_erro(exc)