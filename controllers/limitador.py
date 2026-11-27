import time


class LimitadorTentativas:
    def __init__(self, max_tentativas: int = 5, bloqueio_base: int = 30):
        self.max_tentativas = max_tentativas
        self.bloqueio_base = bloqueio_base
        self._registros: dict[str, dict] = {}

    def verificar(self, chave: str) -> None:
        info = self._registros.get(chave)
        if not info:
            return
        agora = time.time()
        if agora < info["bloqueado_ate"]:
            restante = int(info["bloqueado_ate"] - agora) + 1
            raise ValueError(f"Muitas tentativas. Aguarde {restante}s para tentar novamente.")

    def registrar_falha(self, chave: str) -> None:
        info = self._registros.setdefault(chave, {"falhas": 0, "bloqueado_ate": 0.0})
        info["falhas"] += 1
        if info["falhas"] >= self.max_tentativas:
            fator = info["falhas"] - self.max_tentativas + 1
            info["bloqueado_ate"] = time.time() + (self.bloqueio_base * fator)

    def limpar(self, chave: str) -> None:
        self._registros.pop(chave, None)


LIMITADOR_GLOBAL = LimitadorTentativas()