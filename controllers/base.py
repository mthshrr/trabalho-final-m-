import logging

logger = logging.getLogger("sabor_terra")


def traduzir_erro(exc: Exception) -> str:
    msg = str(exc).lower()
    if "permission denied" in msg or "row-level security" in msg:
        return "Você não tem permissão para realizar esta ação."
    if "limite máximo" in msg:
        return "Você atingiu o limite máximo permitido para sua conta."
    if "foreign key" in msg or "violates" in msg:
        return "Dados inválidos ou categoria não encontrada."
    if "network" in msg or "connection" in msg or "timeout" in msg:
        return "Falha de conexão com o servidor. Tente novamente."
    logger.error("Erro interno capturado: %s", exc)
    return "Não foi possível concluir a operação. Verifique os dados e tente novamente."


class BaseController:
    def __init__(self, sessao: dict):
        self.sessao = sessao

    def exigir_login(self) -> str:
        user_id = self.sessao.get("user_id")
        if not self.sessao.get("logado") or not user_id:
            raise PermissionError("Sessão expirada. Faça login novamente.")
        return user_id