from controllers.base import BaseController, traduzir_erro
from controllers.validacao import (
    limpar_texto,
    validar_inteiro_positivo,
    validar_texto,
    validar_url_opcional,
    validar_uuid,
)
from models.registro import RegistroModel


class RegistroController(BaseController):
    def __init__(self, sessao: dict):
        super().__init__(sessao)
        self.model = RegistroModel(sessao["client"])

    def listar(self) -> tuple[bool, list[dict] | str]:
        try:
            self.exigir_login()
            return True, self.model.listar()
        except Exception as e:
            return False, traduzir_erro(e)

    def _preparar_dados(
        self,
        categoria_id: str,
        titulo: str,
        descricao: str,
        tempo_preparo: str | int,
        rendimento: str,
        ingredientes: str,
        modo_preparo: str,
        dica_chef: str,
        imagem_url: str,
    ) -> dict:
        return {
            "categoria_id": validar_uuid(categoria_id, "Categoria"),
            "titulo": validar_texto(titulo, "Nome da receita", minimo=2, maximo=100),
            "descricao": validar_texto(descricao, "Descrição curta", minimo=5, maximo=400),
            "tempo_preparo": validar_inteiro_positivo(tempo_preparo, "Tempo de preparo (min)", 1, 1440),
            "rendimento": validar_texto(rendimento, "Rendimento", minimo=1, maximo=50),
            "ingredientes": validar_texto(ingredientes, "Ingredientes", minimo=5, maximo=3000),
            "modo_preparo": validar_texto(modo_preparo, "Modo de preparo", minimo=5, maximo=5000),
            "dica_chef": limpar_texto(dica_chef)[:500],
            "imagem_url": validar_url_opcional(imagem_url),
        }

    def criar(
        self,
        categoria_id: str,
        titulo: str,
        descricao: str,
        tempo_preparo: str | int,
        rendimento: str,
        ingredientes: str,
        modo_preparo: str,
        dica_chef: str = "",
        imagem_url: str = "",
    ) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            dados = self._preparar_dados(
                categoria_id, titulo, descricao, tempo_preparo,
                rendimento, ingredientes, modo_preparo, dica_chef, imagem_url
            )
            dados["user_id"] = user_id
            self.model.criar(dados)
            return True, "Receita adicionada ao seu caderno Sabor Terra!"
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, traduzir_erro(e)

    def atualizar(
        self,
        registro_id: str,
        categoria_id: str,
        titulo: str,
        descricao: str,
        tempo_preparo: str | int,
        rendimento: str,
        ingredientes: str,
        modo_preparo: str,
        dica_chef: str = "",
        imagem_url: str = "",
    ) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            rid = validar_uuid(registro_id, "Receita")
            dados = self._preparar_dados(
                categoria_id, titulo, descricao, tempo_preparo,
                rendimento, ingredientes, modo_preparo, dica_chef, imagem_url
            )
            atualizado = self.model.atualizar(rid, user_id, dados)
            if not atualizado:
                return False, "Você não tem permissão para editar esta receita."
            return True, "Receita atualizada com sucesso!"
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, traduzir_erro(e)

    def excluir(self, registro_id: str) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            rid = validar_uuid(registro_id, "Receita")
            self.model.excluir(rid, user_id)
            return True, "Receita excluída."
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, traduzir_erro(e)