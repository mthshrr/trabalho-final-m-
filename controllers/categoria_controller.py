from controllers.base import BaseController, traduzir_erro
from controllers.validacao import validar_texto, validar_uuid
from models.categoria import CategoriaModel


class CategoriaController(BaseController):
    def __init__(self, sessao: dict):
        super().__init__(sessao)
        self.model = CategoriaModel(sessao["client"])

    def listar(self) -> tuple[bool, list[dict] | str]:
        try:
            self.exigir_login()
            return True, self.model.listar()
        except Exception as exc:
            return False, traduzir_erro(exc)

    def criar(self, nome: str, descricao: str = "") -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            nome_limpo = validar_texto(nome, "Título", minimo=2, maximo=80)
            desc_limpa = validar_texto(descricao, "Descrição", minimo=0, maximo=300, obrigatorio=False)
            self.model.criar(nome_limpo, desc_limpa, user_id=user_id)
            return True, "Sugestão salva com sucesso!"
        except ValueError as exc:
            return False, str(exc)
        except Exception as exc:
            return False, traduzir_erro(exc)

    def atualizar(self, categoria_id: str, nome: str, descricao: str = "") -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            cid = validar_uuid(categoria_id, "Categoria")
            nome_limpo = validar_texto(nome, "Título", minimo=2, maximo=80)
            desc_limpa = validar_texto(descricao, "Descrição", minimo=0, maximo=300, obrigatorio=False)
            atualizado = self.model.atualizar(cid, user_id, nome_limpo, desc_limpa)
            if not atualizado:
                return False, "Você não tem permissão para editar esta sugestão."
            return True, "Sugestão atualizada com sucesso!"
        except ValueError as exc:
            return False, str(exc)
        except Exception as exc:
            return False, traduzir_erro(exc)

    def excluir(self, categoria_id: str) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            cid = validar_uuid(categoria_id, "Categoria")
            self.model.excluir(cid, user_id)
            return True, "Sugestão removida."
        except ValueError as exc:
            return False, str(exc)
        except Exception as exc:
            return False, traduzir_erro(exc)