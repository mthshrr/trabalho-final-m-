import flet as ft
from controllers.auth_controller import AuthController
from views.componentes import COR_FUNDO
from views.materias_view import construir_categorias_view
from views.perfil_view import (
    construir_contato_view,
    construir_perfil_view,
    construir_sobre_view,
)
from views.tarefas_view import construir_receitas_view

COR_HEADER = "#3D2E25"
COR_TEXTO_CLARO = "#EDE3D8"


def construir_principal_view(page: ft.Page, sessao: dict, cfg: dict, ao_sair) -> ft.Control:
    aba_ativa = {"nome": "inicio"}

    def eh_mobile() -> bool:
        largura = page.width or 1200
        return largura < 760

    area_conteudo = ft.Container(
        width=float("inf"),
        padding=ft.Padding.symmetric(horizontal=16 if eh_mobile() else 32, vertical=24),
        alignment=ft.Alignment(0, -1),
    )
    barra_links = ft.Row(
        spacing=12 if eh_mobile() else 24,
        run_spacing=8,
        wrap=eh_mobile(),
        alignment=ft.MainAxisAlignment.END,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    def sair(_=None):
        AuthController(sessao, cfg).logout()
        ao_sair()

    def navegar(destino: str):
        verificar = sessao.get("verificar_inatividade")
        if callable(verificar) and verificar():
            ao_sair()
            return

        aba_ativa["nome"] = destino
        atualizar_menu()

        if destino == "inicio":
            conteudo = construir_receitas_view(page, sessao)
        elif destino == "sobre":
            conteudo = construir_sobre_view()
        elif destino == "contato":
            conteudo = construir_contato_view(page, sessao)
        elif destino == "perfil":
            conteudo = construir_perfil_view(page, sessao, sair)
        else:
            conteudo = construir_categorias_view(page, sessao)

        area_conteudo.content = ft.Container(
            width=1200,
            content=conteudo,
        )
        page.update()

    def criar_item_menu(chave: str, rotulo: str) -> ft.Control:
        ativo = aba_ativa["nome"] == chave
        mobile = eh_mobile()
        return ft.Container(
            padding=ft.Padding.only(bottom=4),
            border=ft.Border.only(
                bottom=ft.BorderSide(2, "#d8b498" if ativo else "transparent")
            ),
            ink=True,
            on_click=lambda _: navegar(chave),
            content=ft.Text(
                rotulo,
                size=13 if mobile else 14,
                color="#fffdf9" if ativo else COR_TEXTO_CLARO,
                weight=ft.FontWeight.W_600 if ativo else ft.FontWeight.W_400,
            ),
        )

    def atualizar_menu():
        mobile = eh_mobile()
        barra_links.wrap = mobile
        barra_links.spacing = 12 if mobile else 24
        barra_links.controls = [
            criar_item_menu("inicio", "Início"),
            criar_item_menu("sobre", "Sobre"),
            criar_item_menu("contato", "Opiniões & Contato"),
            criar_item_menu("perfil", "Meu Perfil"),
            criar_item_menu("sugestoes", "Sugestões"),
            ft.OutlinedButton(
                "Sair",
                style=ft.ButtonStyle(
                    color=COR_TEXTO_CLARO,
                    side=ft.BorderSide(1, "#8d7463"),
                    shape=ft.RoundedRectangleBorder(radius=4),
                    padding=ft.Padding.symmetric(horizontal=12 if mobile else 16, vertical=6),
                ),
                on_click=sair,
            ),
        ]

    logo_texto = ft.Text(
        "Sabor Terra",
        font_family="Georgia",
        size=21 if eh_mobile() else 24,
        weight=ft.FontWeight.BOLD,
        color="#fffdf9",
    )

    header = ft.Container(
        width=float("inf"),
        bgcolor=COR_HEADER,
        padding=ft.Padding.symmetric(horizontal=16 if eh_mobile() else 36, vertical=16 if eh_mobile() else 18),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    ink=True,
                    on_click=lambda _: navegar("inicio"),
                    content=logo_texto,
                ),
                barra_links,
            ],
        ),
    )

    rodape = ft.Container(
        width=float("inf"),
        bgcolor=COR_HEADER,
        padding=ft.Padding.symmetric(horizontal=16 if eh_mobile() else 36, vertical=24),
        alignment=ft.Alignment(0, 0),
        content=ft.Text(
            "© 2026 Sabor Terra - Um toque de sofisticação e natureza na sua mesa.",
            size=12 if eh_mobile() else 13,
            color=COR_TEXTO_CLARO,
            text_align=ft.TextAlign.CENTER,
        ),
    )

    def ao_redimensionar(_):
        mobile = eh_mobile()
        header.padding = ft.Padding.symmetric(horizontal=16 if mobile else 36, vertical=16 if mobile else 18)
        area_conteudo.padding = ft.Padding.symmetric(horizontal=16 if mobile else 32, vertical=24)
        rodape.padding = ft.Padding.symmetric(horizontal=16 if mobile else 36, vertical=24)
        logo_texto.size = 21 if mobile else 24
        atualizar_menu()
        page.update()

    page.on_resized = ao_redimensionar
    navegar("inicio")

    return ft.Container(
        width=float("inf"),
        bgcolor=COR_FUNDO,
        expand=True,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            spacing=0,
            controls=[
                header,
                area_conteudo,
                rodape,
            ],
        ),
    )