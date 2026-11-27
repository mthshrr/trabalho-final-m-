from models.categoria import CategoriaModel


class CategoriaController:
    def __init__(self, sessao: dict):
        self.sessao = sessao
        self.model = CategoriaModel(sessao["client"])

    def listar(self) -> tuple[bool, list[dict] | str]:
        if not self.sessao.get("user_id"):
            return False, "Sessão expirada. Faça login novamente."
        try:
            dados = self.model.listar()
            return True, dados
        except Exception as exc:
            print(f"Erro ao listar categorias: {exc}")
            return False, "Não foi possível carregar as sugestões no momento."

    def criar(self, nome: str, descricao: str = "") -> tuple[bool, str]:
        user_id = self.sessao.get("user_id")
        if not user_id:
            return False, "Sessão expirada. Faça login novamente."

        nome_limpo = (nome or "").strip()
        desc_limpa = (descricao or "").strip()

        if len(nome_limpo) < 2 or len(nome_limpo) > 80:
            return False, "O título deve ter entre 2 e 80 caracteres."
        if len(desc_limpa) > 300:
            return False, "A descrição deve ter no máximo 300 caracteres."

        try:
            self.model.criar(nome_limpo, desc_limpa, user_id=user_id)
            return True, "Sugestão salva com sucesso!"
        except Exception as exc:
            print(f"Erro ao criar categoria: {exc}")
            return False, "Não foi possível salvar a sugestão. Tente novamente."

    def atualizar(self, categoria_id: str, nome: str, descricao: str = "") -> tuple[bool, str]:
        if not self.sessao.get("user_id"):
            return False, "Sessão expirada. Faça login novamente."

        nome_limpo = (nome or "").strip()
        desc_limpa = (descricao or "").strip()

        if len(nome_limpo) < 2 or len(nome_limpo) > 80:
            return False, "O título deve ter entre 2 e 80 caracteres."
        if len(desc_limpa) > 300:
            return False, "A descrição deve ter no máximo 300 caracteres."

        try:
            self.model.atualizar(categoria_id, nome_limpo, desc_limpa)
            return True, "Sugestão atualizada com sucesso!"
        except Exception as exc:
            print(f"Erro ao atualizar categoria: {exc}")
            return False, "Não foi possível atualizar a sugestão. Tente novamente."

    def excluir(self, categoria_id: str) -> tuple[bool, str]:
        if not self.sessao.get("user_id"):
            return False, "Sessão expirada. Faça login novamente."
        try:
            self.model.excluir(categoria_id)
            return True, "Sugestão removida."
        except Exception as exc:
            print(f"Erro ao excluir categoria: {exc}")
            return False, "Não foi possível excluir a sugestão. Tente novamente."