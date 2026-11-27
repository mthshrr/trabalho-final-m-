import flet as ft
from controllers.perfil_controller import PerfilController
from views.componentes import (
    COR_BEGE_HERO,
    COR_BEGE_SECAO,
    COR_BORDA,
    COR_BORDA_CARD,
    COR_BRONZE,
    COR_BRONZE_ESCURO,
    COR_CARD,
    COR_ERRO,
    COR_FORM_CONTATO,
    COR_MARROM_ESCURO,
    COR_TEXTO_MEDIO,
    COR_TEXTO_SUAVE,
    SOMBRA_CARD,
    botao_contorno,
    botao_terracota,
    confirmar_exclusao,
    mostrar_aviso,
)


def construir_sobre_view() -> ft.Control:
    fallback_banner = ft.Container(
        height=320,
        width=float("inf"),
        bgcolor=COR_BEGE_SECAO,
        border_radius=4,
        alignment=ft.Alignment(0, 0),
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Text("SABOR TERRA", font_family="Georgia", size=34, color=COR_MARROM_ESCURO),
                ft.Text("INGREDIENTES PUROS • CULINÁRIA DE RAIZ", size=12, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
            ],
        ),
    )

    return ft.Container(
        bgcolor=COR_CARD,
        border_radius=5,
        shadow=SOMBRA_CARD,
        padding=36,
        content=ft.Column(
            spacing=22,
            controls=[
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        controls=[
                            ft.Text("NOSSA ESSÊNCIA", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                            ft.Text("Sobre o Sabor Terra", font_family="Georgia", size=32, color=COR_MARROM_ESCURO),
                        ],
                    ),
                ),
                ft.Container(
                    height=320,
                    width=float("inf"),
                    border_radius=4,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=ft.Image(
                        src="/sobre_cozinha.jpg",
                        width=float("inf"),
                        height=320,
                        fit=ft.BoxFit.COVER,
                        error_content=fallback_banner,
                    ),
                ),
                ft.Column(
                    spacing=16,
                    controls=[
                        ft.Text(
                            spans=[
                                ft.TextSpan("Nascido da paixão por ingredientes puros e pela culinária de raiz, o "),
                                ft.TextSpan("Sabor Terra", style=ft.TextStyle(weight=ft.FontWeight.BOLD)),
                                ft.TextSpan(" é o seu livro de receitas digital definitivo."),
                            ],
                            size=16,
                            color=COR_TEXTO_MEDIO,
                        ),
                        ft.Text(
                            "Acreditamos que a alta gastronomia não precisa ser inalcançável. "
                            "Com tons terrosos e uma estética clean, nosso design reflete exatamente "
                            "o que queremos entregar em nossos pratos: algo orgânico, sofisticado, "
                            "mas incrivelmente acolhedor.",
                            size=16,
                            color=COR_TEXTO_MEDIO,
                        ),
                        ft.Text(
                            "Nossa seleção de receitas foi pensada para surpreender seus convidados e aquecer sua alma.",
                            size=16,
                            color=COR_TEXTO_MEDIO,
                        ),
                    ],
                ),
            ],
        ),
    )


def construir_contato_view(page: ft.Page) -> ft.Control:
    tf_nome = ft.TextField(label="Nome completo", hint_text="Digite seu nome", bgcolor="#FFFDFC", border_color="#DDD0C2", border_radius=3)
    tf_email = ft.TextField(label="E-mail", hint_text="Digite seu e-mail", bgcolor="#FFFDFC", border_color="#DDD0C2", border_radius=3)
    tf_assunto = ft.TextField(label="Assunto", hint_text="Sugestão, dúvida, parceria...", bgcolor="#FFFDFC", border_color="#DDD0C2", border_radius=3)
    tf_msg = ft.TextField(label="Mensagem", hint_text="Escreva sua mensagem...", multiline=True, min_lines=4, bgcolor="#FFFDFC", border_color="#DDD0C2", border_radius=3)

    def enviar(_):
        if not tf_nome.value or not tf_email.value or not tf_msg.value:
            mostrar_aviso(page, "Preencha nome, e-mail e mensagem.", erro=True)
            return
        tf_nome.value = ""
        tf_email.value = ""
        tf_assunto.value = ""
        tf_msg.value = ""
        mostrar_aviso(page, "Mensagem enviada com sucesso para o Sabor Terra!")
        page.update()

    hero_contato = ft.Container(
        bgcolor=COR_BEGE_HERO,
        border=ft.Border.all(1, "#DCCDBD"),
        border_radius=5,
        padding=ft.Padding.symmetric(horizontal=24, vertical=44),
        alignment=ft.Alignment(0, 0),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=14,
            controls=[
                ft.Text("SABOR TERRA • NOSSA CONEXÃO", size=11, color=COR_BRONZE_ESCURO, weight=ft.FontWeight.W_600),
                ft.Text("Vamos conversar sobre gastronomia?", font_family="Georgia", size=30, color="#30251F"),
                ft.Container(
                    width=620,
                    content=ft.Text(
                        "Toda boa experiência começa com uma troca de ideias. "
                        "Compartilhe sugestões, descubra novos sabores e faça parte da nossa história.",
                        size=14,
                        color="#716156",
                        text_align=ft.TextAlign.CENTER,
                    ),
                ),
            ],
        ),
    )

    coluna_info = ft.Container(
        col={"xs": 12, "md": 5},
        padding=ft.Padding.only(top=12, right=16),
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Text("FALE CONOSCO", size=11, color=COR_BRONZE_ESCURO, weight=ft.FontWeight.W_600),
                ft.Text("Toda grande receita começa com uma boa conversa.", font_family="Georgia", size=24, color="#30251F"),
                ft.Text(
                    "Quer sugerir um prato, compartilhar uma experiência ou tirar dúvidas sobre nossas receitas? "
                    "Será um prazer receber sua mensagem.",
                    size=14,
                    color="#716156",
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    spacing=16,
                    controls=[
                        ft.Text("01", color="#A17A5E", size=13, weight=ft.FontWeight.BOLD),
                        ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("E-mail", weight=ft.FontWeight.W_600, color="#30251F", size=14),
                                ft.Text("contato@saborterra.com.br", color="#716156", size=13),
                            ],
                        ),
                    ],
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    spacing=16,
                    controls=[
                        ft.Text("02", color="#A17A5E", size=13, weight=ft.FontWeight.BOLD),
                        ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("Instagram", weight=ft.FontWeight.W_600, color="#30251F", size=14),
                                ft.Text("@saborterra.gastronomia", color="#716156", size=13),
                            ],
                        ),
                    ],
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    spacing=16,
                    controls=[
                        ft.Text("03", color="#A17A5E", size=13, weight=ft.FontWeight.BOLD),
                        ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("Nossa cozinha", weight=ft.FontWeight.W_600, color="#30251F", size=14),
                                ft.Text("Atendimento online\nNovas receitas publicadas quinzenalmente", color="#716156", size=13),
                            ],
                        ),
                    ],
                ),
            ],
        ),
    )

    coluna_form = ft.Container(
        col={"xs": 12, "md": 7},
        bgcolor=COR_FORM_CONTATO,
        border=ft.Border.all(1, COR_BORDA_CARD),
        border_radius=5,
        padding=34,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Text("SUA OPINIÃO É IMPORTANTE", size=11, color=COR_BRONZE_ESCURO, weight=ft.FontWeight.W_600),
                ft.Text("Envie sua mensagem", font_family="Georgia", size=22, color="#30251F"),
                ft.Text("Preencha os campos abaixo e compartilhe sua ideia conosco.", size=13, color="#817267"),
                tf_nome,
                tf_email,
                tf_assunto,
                tf_msg,
                botao_terracota("ENVIAR MENSAGEM", enviar, escuro=True),
            ],
        ),
    )

    return ft.Column(
        spacing=32,
        controls=[
            hero_contato,
            ft.ResponsiveRow(spacing=32, run_spacing=24, controls=[coluna_info, coluna_form]),
        ],
    )


def construir_perfil_view(page: ft.Page, sessao: dict, ao_excluir_conta) -> ft.Control:
    ctrl = PerfilController(sessao)
    ok, perfil = ctrl.obter_perfil()
    nome_atual = perfil.get("nome", "") if ok and isinstance(perfil, dict) else ""

    tf_nome = ft.TextField(
        label="Seu nome de Chef / Membro",
        value=nome_atual,
        width=360,
        bgcolor="#FFFDFC",
        border_color=COR_BORDA,
    )

    def salvar_nome(_):
        ok_up, msg = ctrl.atualizar_nome(tf_nome.value)
        mostrar_aviso(page, msg, erro=not ok_up)
        page.update()

    def excluir_conta():
        ok_del, msg = ctrl.excluir_perfil()
        mostrar_aviso(page, msg, erro=not ok_del)
        if ok_del:
            ao_excluir_conta()

    return ft.Column(
        spacing=22,
        controls=[
            ft.Column(
                spacing=6,
                controls=[
                    ft.Text("CONTA EXCLUSIVA", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                    ft.Text("Meu Perfil Gastronômico", font_family="Georgia", size=30, color=COR_MARROM_ESCURO),
                ],
            ),
            ft.Container(
                bgcolor=COR_CARD,
                border_radius=5,
                shadow=SOMBRA_CARD,
                padding=28,
                content=ft.Column(
                    spacing=16,
                    controls=[
                        ft.Text(f"E-mail cadastrado: {sessao.get('email', '')}", size=14, color=COR_TEXTO_SUAVE),
                        tf_nome,
                        ft.Row(
                            spacing=12,
                            controls=[
                                botao_terracota("Salvar alterações", salvar_nome),
                                botao_contorno(
                                    "Excluir meu perfil",
                                    lambda _: confirmar_exclusao(
                                        page,
                                        "Excluir perfil",
                                        "Tem certeza que deseja apagar seus dados de perfil?",
                                        excluir_conta,
                                    ),
                                    cor_texto=COR_ERRO,
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        ],
    )