import flet as ft

COR_FUNDO = "#f7f3ed"
COR_MARROM_ESCURO = "#49382e"
COR_MARROM_TEXTO = "#40352d"
COR_MARROM_BOTAO = "#72543e"
COR_BOTAO_CONTATO = "#352820"
COR_BRONZE = "#a17b55"
COR_BRONZE_ESCURO = "#94694E"
COR_DOURADO_HOVER = "#d6b58c"
COR_BEGE_SECAO = "#eee5d9"
COR_BEGE_HERO = "#EDE5DA"
COR_BEGE_DICA = "#e4d6c5"
COR_CARD = "#fffdf9"
COR_FORM_CONTATO = "#F9F6F0"
COR_TEXTO_SUAVE = "#76685c"
COR_TEXTO_MEDIO = "#66594e"
COR_BORDA = "#ded3c6"
COR_BORDA_CARD = "#E8DED2"
COR_ERRO = "#9e3b33"
COR_SUCESSO = "#4a6b48"

SOMBRA_CARD = ft.BoxShadow(
    spread_radius=0,
    blur_radius=15,
    color="#14413023",
    offset=ft.Offset(0, 4),
)


def mostrar_aviso(page: ft.Page, mensagem: str, erro: bool = False) -> None:
    sb = ft.SnackBar(
        content=ft.Text(mensagem, color="#fffdf9", weight=ft.FontWeight.W_500),
        bgcolor=COR_ERRO if erro else COR_SUCESSO,
        duration=3500,
    )
    page.show_dialog(sb)


def botao_terracota(texto: str, on_click, largura: int | None = None, escuro: bool = False) -> ft.Container:
    cor_bg = COR_BOTAO_CONTATO if escuro else COR_MARROM_BOTAO
    return ft.Container(
        content=ft.Text(
            texto,
            color="#FFFFFF",
            weight=ft.FontWeight.W_600,
            size=13,
        ),
        bgcolor=cor_bg,
        padding=ft.Padding.symmetric(horizontal=20, vertical=12),
        border_radius=3,
        width=largura,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=on_click,
    )


def botao_contorno(texto: str, on_click, cor_texto: str = COR_MARROM_ESCURO) -> ft.Container:
    return ft.Container(
        content=ft.Text(texto, color=cor_texto, weight=ft.FontWeight.W_600, size=12),
        bgcolor=COR_CARD,
        border=ft.Border.all(1, COR_BORDA),
        padding=ft.Padding.symmetric(horizontal=14, vertical=9),
        border_radius=3,
        ink=True,
        on_click=on_click,
    )


def confirmar_exclusao(page: ft.Page, titulo: str, descricao: str, on_confirmar) -> None:
    def fechar(_):
        page.pop_dialog()

    def confirmar(_):
        page.pop_dialog()
        on_confirmar()

    dlg = ft.AlertDialog(
        modal=True,
        bgcolor=COR_CARD,
        title=ft.Text(titulo, font_family="Georgia", color=COR_MARROM_ESCURO, weight=ft.FontWeight.BOLD),
        content=ft.Text(descricao, color=COR_MARROM_TEXTO),
        actions=[
            ft.TextButton("Cancelar", on_click=fechar),
            ft.Container(
                content=ft.Text("Sim, excluir", color="#FFFFFF", weight=ft.FontWeight.W_600, size=13),
                bgcolor=COR_ERRO,
                padding=ft.Padding.symmetric(horizontal=16, vertical=10),
                border_radius=3,
                ink=True,
                on_click=confirmar,
            ),
        ],
    )
    page.show_dialog(dlg)