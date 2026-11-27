import os
import time
import flet as ft
from config import carregar_configuracao
from models.database import criar_cliente_supabase
from views.componentes import COR_FUNDO
from views.login_view import construir_login_view
from views.principal_view import construir_principal_view

CFG = carregar_configuracao()
TEMPO_EXPIRACAO_SEGUNDOS = 15 * 60


def main(page: ft.Page):
    page.title = "Sabor Terra | Gastronomia Sofisticada"
    page.bgcolor = COR_FUNDO
    page.padding = 0
    page.spacing = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    sessao = {
        "client": criar_cliente_supabase(CFG),
        "logado": False,
        "user_id": None,
        "email": None,
        "ultima_atividade": time.time(),
    }

    def verificar_inatividade() -> bool:
        if sessao["logado"] and (time.time() - sessao["ultima_atividade"] > TEMPO_EXPIRACAO_SEGUNDOS):
            sessao["client"] = criar_cliente_supabase(CFG)
            sessao["logado"] = False
            sessao["user_id"] = None
            sessao["email"] = None
            return True
        sessao["ultima_atividade"] = time.time()
        return False

    def renderizar():
        verificar_inatividade()
        page.controls.clear()
        if sessao.get("logado") and sessao.get("user_id"):
            page.add(construir_principal_view(page, sessao, CFG, renderizar))
        else:
            page.add(construir_login_view(page, sessao, CFG, renderizar))
        page.update()

    renderizar()


if __name__ == "__main__":
    os.makedirs("assets/pratos", exist_ok=True)
    host = os.environ.get("HOST", "0.0.0.0")
    porta = int(os.environ.get("PORT", 8080))
    ft.run(
        main,
        view=ft.AppView.WEB_BROWSER,
        host=host,
        port=porta,
        assets_dir="assets",
    )