import flet as ft
from controllers.auth_controller import AuthController
from views.componentes import (
    COR_BEGE_SECAO,
    COR_BORDA,
    COR_BORDA_CARD,
    COR_BRONZE,
    COR_BRONZE_ESCURO,
    COR_CARD,
    COR_DOURADO_HOVER,
    COR_FUNDO,
    COR_MARROM_BOTAO,
    COR_MARROM_ESCURO,
    COR_TEXTO_SUAVE,
    SOMBRA_CARD,
    mostrar_aviso,
)


def construir_login_view(page: ft.Page, sessao: dict, cfg, ao_autenticar) -> ft.Control:
    auth = AuthController(sessao, cfg)
    modo_cadastro = {"ativo": False}

    campo_nome = ft.TextField(
        label="Nome completo",
        hint_text="Digite seu nome",
        color=ft.Colors.BLACK,
        cursor_color=ft.Colors.BLACK,
        bgcolor="#FFFDFC",
        border_color="#DDD0C2",
        focused_border_color=COR_BRONZE_ESCURO,
        border_radius=3,
        visible=False,
    )
    campo_email = ft.TextField(
        label="E-mail",
        hint_text="Digite seu e-mail",
        color=ft.Colors.BLACK,
        cursor_color=ft.Colors.BLACK,
        bgcolor="#FFFDFC",
        border_color="#DDD0C2",
        focused_border_color=COR_BRONZE_ESCURO,
        border_radius=3,
    )
    campo_senha = ft.TextField(
        label="Senha",
        hint_text="Mínimo 8 caracteres",
        color=ft.Colors.BLACK,
        cursor_color=ft.Colors.BLACK,
        password=True,
        can_reveal_password=True,
        bgcolor="#FFFDFC",
        border_color="#DDD0C2",
        focused_border_color=COR_BRONZE_ESCURO,
        border_radius=3,
    )

    titulo_form = ft.Text(
        "Acesse o livro de receitas",
        font_family="Georgia",
        size=24,
        color=COR_MARROM_ESCURO,
    )
    subtitulo_form = ft.Text(
        "Entre com sua conta para ter acesso às receitas especiais do Sabor Terra.",
        size=13,
        color=COR_TEXTO_SUAVE,
    )
    texto_botao = ft.Text(
        "ENTRAR NO SABOR TERRA",
        color="#FFFFFF",
        weight=ft.FontWeight.W_600,
        size=12,
    )
    texto_alternar = ft.Text(
        "Ainda não tem conta? Cadastre-se aqui",
        color=COR_BRONZE_ESCURO,
        weight=ft.FontWeight.W_600,
        size=13,
    )

    def alternar_modo(_):
        modo_cadastro["ativo"] = not modo_cadastro["ativo"]
        ativo = modo_cadastro["ativo"]
        campo_nome.visible = ativo
        titulo_form.value = "Crie sua conta Sabor Terra" if ativo else "Acesse o livro de receitas"
        subtitulo_form.value = (
            "Cadastre-se gratuitamente para desbloquear todas as receitas e salvar suas criações."
            if ativo
            else "Entre com sua conta para ter acesso às receitas especiais do Sabor Terra."
        )
        texto_botao.value = "CRIAR CONTA E ACESSAR" if ativo else "ENTRAR NO SABOR TERRA"
        texto_alternar.value = (
            "Já possui uma conta? Faça login"
            if ativo
            else "Ainda não tem conta? Cadastre-se aqui"
        )
        page.update()

    def submeter(_):
        if modo_cadastro["ativo"]:
            ok, msg = auth.cadastrar(campo_nome.value, campo_email.value, campo_senha.value)
        else:
            ok, msg = auth.login(campo_email.value, campo_senha.value)

        mostrar_aviso(page, msg, erro=not ok)
        if ok:
            ao_autenticar()

    campo_senha.on_submit = submeter

    header = ft.Container(
        width=float("inf"),
        bgcolor=COR_MARROM_ESCURO,
        padding=ft.Padding.symmetric(horizontal=28, vertical=20),
        content=ft.Row(
            wrap=True,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            run_spacing=8,
            controls=[
                ft.Text(
                    "Sabor Terra",
                    font_family="Georgia",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=COR_FUNDO,
                ),
                ft.Text(
                    "GASTRONOMIA SOFISTICADA • ÁREA EXCLUSIVA",
                    size=11,
                    color=COR_DOURADO_HOVER,
                    weight=ft.FontWeight.W_600,
                ),
            ],
        ),
    )

    cartao_apresentacao = ft.Container(
        width=460,
        padding=36,
        bgcolor=COR_BEGE_SECAO,
        border=ft.Border.all(1, COR_BORDA),
        border_radius=6,
        content=ft.Column(
            spacing=18,
            controls=[
                ft.Text(
                    "GASTRONOMIA COM ESSÊNCIA",
                    size=11,
                    color=COR_BRONZE,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Sabores que encantam, experiências que permanecem.",
                    font_family="Georgia",
                    size=30,
                    color=COR_MARROM_ESCURO,
                ),
                ft.Text(
                    "Descubra receitas especiais que unem ingredientes naturais, "
                    "técnicas cuidadosas e apresentações sofisticadas.\n\n"
                    "Para visualizar o catálogo completo, dicas do chef e gerenciar "
                    "seu caderno gastronômico, identifique-se ao lado.",
                    size=14,
                    color=COR_TEXTO_SUAVE,
                ),
                ft.Divider(color=COR_BORDA),
                ft.Text(
                    "✦ Bacalhau Confitado   ✦ Risoto de Cogumelos Selvagens\n"
                    "✦ Filé Mignon ao Vinho   ✦ Tiramisù Clássico",
                    font_family="Georgia",
                    size=13,
                    color=COR_MARROM_ESCURO,
                ),
            ],
        ),
    )

    cartao_form = ft.Container(
        width=430,
        padding=38,
        bgcolor=COR_CARD,
        border=ft.Border.all(1, COR_BORDA_CARD),
        border_radius=5,
        shadow=SOMBRA_CARD,
        content=ft.Column(
            spacing=18,
            controls=[
                ft.Text("ACESSO RESTRITO", size=11, color=COR_BRONZE_ESCURO, weight=ft.FontWeight.W_600),
                titulo_form,
                subtitulo_form,
                campo_nome,
                campo_email,
                campo_senha,
                ft.Container(
                    content=texto_botao,
                    bgcolor=COR_MARROM_BOTAO,
                    padding=ft.Padding.symmetric(vertical=15),
                    border_radius=3,
                    alignment=ft.Alignment(0, 0),
                    ink=True,
                    on_click=submeter,
                ),
                ft.Container(
                    content=texto_alternar,
                    alignment=ft.Alignment(0, 0),
                    padding=ft.Padding.only(top=6),
                    ink=True,
                    on_click=alternar_modo,
                ),
            ],
        ),
    )

    footer = ft.Container(
        width=float("inf"),
        bgcolor=COR_MARROM_ESCURO,
        padding=22,
        alignment=ft.Alignment(0, 0),
        content=ft.Text(
            "© 2026 Sabor Terra - Um toque de sofisticação e natureza na sua mesa.",
            color="#e8ded2",
            size=13,
            text_align=ft.TextAlign.CENTER,
        ),
    )

    return ft.Column(
        expand=True,
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            header,
            ft.Container(
                width=float("inf"),
                bgcolor=COR_FUNDO,
                padding=ft.Padding.symmetric(horizontal=20, vertical=48),
                alignment=ft.Alignment(0, 0),
                content=ft.Row(
                    wrap=True,
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=40,
                    run_spacing=28,
                    controls=[cartao_apresentacao, cartao_form],
                ),
            ),
            footer,
        ],
    )