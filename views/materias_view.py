import flet as ft
from controllers.categoria_controller import CategoriaController
from views.componentes import (
    COR_BEGE_SECAO,
    COR_BORDA,
    COR_BORDA_CARD,
    COR_BRONZE,
    COR_BRONZE_ESCURO,
    COR_CARD,
    COR_ERRO,
    COR_MARROM_ESCURO,
    COR_TEXTO_SUAVE,
    SOMBRA_CARD,
    botao_contorno,
    botao_terracota,
    confirmar_exclusao,
    mostrar_aviso,
)

SUGESTOES_PRONTAS = [
    ("Entradas & Petiscos", "Bruschettas, carpaccios e pequenas porções para abrir o apetite."),
    ("Massas & Risotos", "Receitas artesanais cremosas com ervas frescas e queijos nobres."),
    ("Frutos do Mar", "Preparos leves com peixes, camarões e toques cítricos."),
    ("Carnes & Grelhados", "Cortes selecionados com molhos encorpados e acompanhamentos."),
    ("Sobremesas Autorais", "Doces delicados com chocolate, frutas e especiarias."),
    ("Jantar Especial", "Sugestões completas para noites memoráveis à mesa."),
]


def construir_categorias_view(page: ft.Page, sessao: dict) -> ft.Control:
    ctrl = CategoriaController(sessao)

    tf_nome = ft.TextField(
        label="Título da sugestão ou categoria",
        hint_text="Ex: Entradas, Sobremesas, Jantar Especial...",
        bgcolor="#FFFDFC",
        border_color=COR_BORDA,
        border_radius=4,
    )
    tf_desc = ft.TextField(
        label="Descrição breve (opcional)",
        hint_text="Ex: Pratos leves para ocasiões especiais...",
        bgcolor="#FFFDFC",
        border_color=COR_BORDA,
        border_radius=4,
    )
    txt_contador = ft.Text("0 sugestões salvas", size=12, color=COR_BRONZE_ESCURO, weight=ft.FontWeight.W_600)
    grid_sugestoes = ft.ResponsiveRow(spacing=20, run_spacing=20)

    def carregar():
        ok, dados = ctrl.listar()
        grid_sugestoes.controls.clear()
        if not ok:
            mostrar_aviso(page, str(dados), erro=True)
            txt_contador.value = "0 sugestões salvas"
            page.update()
            return

        total = len(dados)
        txt_contador.value = f"{total} {'sugestão salva' if total == 1 else 'sugestões salvas'}"

        if not dados:
            grid_sugestoes.controls.append(
                ft.Container(
                    col=12,
                    padding=24,
                    bgcolor=COR_CARD,
                    border=ft.Border.all(1, COR_BORDA_CARD),
                    border_radius=5,
                    content=ft.Text(
                        "Nenhuma sugestão cadastrada ainda. Adicione uma acima ou clique nas opções rápidas.",
                        color=COR_TEXTO_SUAVE,
                        size=14,
                    ),
                )
            )
        else:
            for idx, item in enumerate(dados, start=1):
                grid_sugestoes.controls.append(
                    ft.Container(
                        col={"xs": 12, "sm": 6, "md": 4},
                        bgcolor=COR_CARD,
                        border=ft.Border.all(1, COR_BORDA_CARD),
                        border_radius=5,
                        shadow=SOMBRA_CARD,
                        padding=22,
                        content=ft.Column(
                            spacing=14,
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Column(
                                    spacing=8,
                                    controls=[
                                        ft.Text(f"SUGESTÃO {idx:02d}", size=10, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                        ft.Text(item["nome"], font_family="Georgia", size=19, color=COR_MARROM_ESCURO),
                                        ft.Text(
                                            item.get("descricao") or "Categoria personalizada do Sabor Terra.",
                                            size=13,
                                            color=COR_TEXTO_SUAVE,
                                            max_lines=3,
                                            overflow=ft.TextOverflow.ELLIPSIS,
                                        ),
                                    ],
                                ),
                                ft.Row(
                                    spacing=8,
                                    controls=[
                                        botao_contorno("Editar", lambda _, c=item: abrir_edicao(c)),
                                        botao_contorno(
                                            "Excluir",
                                            lambda _, c=item: confirmar_exclusao(
                                                page,
                                                "Excluir sugestão",
                                                f"Remover '{c['nome']}'? As receitas vinculadas a ela também serão removidas.",
                                                lambda: (ctrl.excluir(c["id"]), carregar()),
                                            ),
                                            cor_texto=COR_ERRO,
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    )
                )
        page.update()

    def adicionar(_):
        ok, msg = ctrl.criar(tf_nome.value, tf_desc.value)
        mostrar_aviso(page, msg, erro=not ok)
        if ok:
            tf_nome.value = ""
            tf_desc.value = ""
            carregar()
        else:
            page.update()

    def adicionar_rapida(nome_sug: str, desc_sug: str):
        ok, msg = ctrl.criar(nome_sug, desc_sug)
        mostrar_aviso(page, msg, erro=not ok)
        if ok:
            carregar()
        else:
            page.update()

    def abrir_edicao(item: dict):
        ed_nome = ft.TextField(label="Título da sugestão", value=item["nome"], bgcolor="#FFFDFC", border_color=COR_BORDA)
        ed_desc = ft.TextField(label="Descrição", value=item.get("descricao", ""), multiline=True, min_lines=2, bgcolor="#FFFDFC", border_color=COR_BORDA)

        def salvar_edicao(_):
            ok, msg = ctrl.atualizar(item["id"], ed_nome.value, ed_desc.value)
            mostrar_aviso(page, msg, erro=not ok)
            if ok:
                page.pop_dialog()
                carregar()

        dlg = ft.AlertDialog(
            modal=True,
            bgcolor=COR_CARD,
            title=ft.Text("Editar Sugestão", font_family="Georgia", color=COR_MARROM_ESCURO),
            content=ft.Column(tight=True, width=420, spacing=12, controls=[ed_nome, ed_desc]),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda _: page.pop_dialog()),
                botao_terracota("Salvar alterações", salvar_edicao),
            ],
        )
        page.show_dialog(dlg)

    chips_inspiracao = [
        ft.Container(
            bgcolor=COR_BEGE_SECAO,
            border=ft.Border.all(1, "#D6C5B3"),
            border_radius=20,
            padding=ft.Padding.symmetric(horizontal=14, vertical=8),
            ink=True,
            on_click=lambda _, n=nome_s, d=desc_s: adicionar_rapida(n, d),
            content=ft.Text(f"+ {nome_s}", size=12, color=COR_MARROM_ESCURO, weight=ft.FontWeight.W_500),
        )
        for nome_s, desc_s in SUGESTOES_PRONTAS
    ]

    card_formulario = ft.Container(
        bgcolor=COR_CARD,
        border=ft.Border.all(1, COR_BORDA_CARD),
        border_radius=5,
        shadow=SOMBRA_CARD,
        padding=28,
        content=ft.Column(
            spacing=18,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("Nova Sugestão ou Categoria", font_family="Georgia", size=20, color=COR_MARROM_ESCURO),
                        txt_contador,
                    ],
                ),
                ft.ResponsiveRow(
                    spacing=16,
                    run_spacing=12,
                    controls=[
                        ft.Container(col={"xs": 12, "md": 6}, content=tf_nome),
                        ft.Container(col={"xs": 12, "md": 6}, content=tf_desc),
                    ],
                ),
                botao_terracota("Salvar Sugestão", adicionar, escuro=True),
                ft.Column(
                    spacing=8,
                    controls=[
                        ft.Text("ADICIONAR COM 1 CLIQUE:", size=10, color=COR_BRONZE_ESCURO, weight=ft.FontWeight.BOLD),
                        ft.Row(wrap=True, spacing=8, run_spacing=8, controls=chips_inspiracao),
                    ],
                ),
            ],
        ),
    )

    carregar()
    return ft.Column(
        spacing=24,
        controls=[
            ft.Column(
                spacing=6,
                controls=[
                    ft.Text("CURADORIA & INSPIRAÇÃO", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                    ft.Text("Sugestões Gastronômicas", font_family="Georgia", size=30, color=COR_MARROM_ESCURO),
                ],
            ),
            card_formulario,
            grid_sugestoes,
        ],
    )