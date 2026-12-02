import os
import unicodedata
import flet as ft
from controllers.categoria_controller import CategoriaController
from controllers.registro_controller import RegistroController
from views.componentes import (
    COR_BEGE_DICA,
    COR_BEGE_SECAO,
    COR_BORDA,
    COR_BRONZE,
    COR_CARD,
    COR_ERRO,
    COR_MARROM_BOTAO,
    COR_MARROM_ESCURO,
    COR_TEXTO_MEDIO,
    COR_TEXTO_SUAVE,
    SOMBRA_CARD,
    botao_contorno,
    botao_terracota,
    confirmar_exclusao,
    mostrar_aviso,
)


def _normalizar_nome_arquivo(nome: str) -> str:
    sem_ext = os.path.splitext(nome)[0]
    sem_acento = "".join(
        c for c in unicodedata.normalize("NFD", sem_ext) if unicodedata.category(c) != "Mn"
    )
    return "_".join(sem_acento.lower().replace("_", " ").split())


def _buscar_arquivo_local(caminho_prato: str) -> str:
    """Verifica se o arquivo existe em assets/pratos/ (ignorando extensão, acentos e maiúsculas)."""
    if not caminho_prato or not caminho_prato.startswith("/pratos/"):
        return ""
    nome_arquivo = caminho_prato.removeprefix("/pratos/")
    pasta = os.path.join("assets", "pratos")
    if os.path.isfile(os.path.join(pasta, nome_arquivo)):
        return caminho_prato

    alvo = _normalizar_nome_arquivo(nome_arquivo)
    if alvo and os.path.isdir(pasta):
        for arq in os.listdir(pasta):
            caminho_completo = os.path.join(pasta, arq)
            if os.path.isfile(caminho_completo) and _normalizar_nome_arquivo(arq) == alvo:
                return f"/pratos/{arq}"
    return ""


def resolver_imagem_receita(receita: dict) -> str:
    """Busca o arquivo local (por imagem_local ou pelo título da receita) ou usa a imagem_url."""
    local_cfg = (receita.get("imagem_local") or "").strip()
    if local_cfg:
        encontrado = _buscar_arquivo_local(local_cfg)
        if encontrado:
            return encontrado

    titulo = (receita.get("titulo") or "").strip()
    if titulo:
        encontrado_titulo = _buscar_arquivo_local(f"/pratos/{titulo}")
        if encontrado_titulo:
            return encontrado_titulo

    url = (receita.get("imagem_url") or "").strip()
    if url.startswith("/pratos/"):
        return _buscar_arquivo_local(url)
    return url


CATALOGO_SABOR_TERRA = [
    {
        "secao": "destaque",
        "categoria": "Frutos do Mar",
        "titulo": "Bacalhau Confitado",
        "descricao": "Lascas delicadas de bacalhau preparadas lentamente no azeite, acompanhadas de ervas e ingredientes selecionados.",
        "sobre_prato_titulo": "Delicadeza e sabor em harmonia",
        "sobre_prato": (
            "O preparo em baixa temperatura mantém o peixe macio e suculento. O azeite, o alho e as ervas "
            "acrescentam aroma e sabor sem esconder a característica principal do bacalhau. "
            "É uma ótima opção para um almoço especial ou um jantar elegante."
        ),
        "tempo_preparo": 25,
        "tempo_cozimento": "40 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/bacalhau_confitado.jpg",
        "imagem_url": "https://bacalalo.com/cdn/shop/articles/ed2a1dd5aad71d719becf3cff83120e4.jpg?crop=center&height=427&v=1780792246&width=640",
        "ingredientes": (
            "800 g de lombo de bacalhau dessalgado\n"
            "500 ml de azeite de oliva\n"
            "4 dentes de alho levemente amassados\n"
            "2 ramos de alecrim\n"
            "2 ramos de tomilho\n"
            "1 folha de louro\n"
            "300 g de batatas pequenas\n"
            "Tomates-cereja a gosto\n"
            "Azeitonas pretas a gosto\n"
            "Pimenta-do-reino a gosto\n"
            "Sal, se necessário"
        ),
        "modo_preparo": (
            "Prepare as batatas: Cozinhe as batatas em água até ficarem macias, mas ainda firmes. Escorra e reserve.\n"
            "Aromatize o azeite: Coloque o azeite em uma panela ou assadeira funda. Acrescente o alho, o alecrim, o tomilho e o louro. Aqueça em fogo baixo, sem deixar ferver.\n"
            "Prepare o bacalhau: Adicione os pedaços de bacalhau ao azeite aromatizado. Mantenha o fogo baixo por cerca de 25 a 35 minutos, até o peixe ficar macio e se separar em lascas.\n"
            "Finalize os acompanhamentos: Em uma frigideira, aqueça um pouco do azeite utilizado no preparo. Salteie as batatas e os tomates-cereja e acrescente as azeitonas.\n"
            "Monte e sirva: Disponha o bacalhau no prato com os acompanhamentos. Regue com um pouco do azeite aromatizado e finalize com ervas frescas."
        ),
        "dica_chef": "Seque bem o bacalhau antes do preparo. Isso ajuda a preservar sua textura e evita o excesso de água durante o cozimento.",
    },
    {
        "secao": "destaque",
        "categoria": "Massas & Risotos",
        "titulo": "Risoto de Cogumelos Selvagens",
        "descricao": "Arroz cremoso preparado com cogumelos selecionados, parmesão e um toque especial de ervas.",
        "sobre_prato_titulo": "Cremosidade e personalidade",
        "sobre_prato": (
            "O segredo de um bom risoto está na adição gradual do caldo e na atenção durante o cozimento. "
            "Nesta versão, os cogumelos trazem um sabor marcante, enquanto a manteiga e o parmesão "
            "garantem uma textura cremosa e delicada."
        ),
        "tempo_preparo": 15,
        "tempo_cozimento": "25 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Risoto_Cogumelos_Selvagens.jpg",
        "imagem_url": "https://images.squarespace-cdn.com/content/v1/5f063187ead18a2e98ba7f9b/1656861607498-FSKLSWD7ORQTDGHF7CEW/starchefs-alex-hong-10.JPG",
        "ingredientes": (
            "320 g de arroz arbóreo\n"
            "250 g de cogumelos variados\n"
            "1 litro de caldo de legumes quente\n"
            "1 cebola pequena picada\n"
            "2 dentes de alho picados\n"
            "100 ml de vinho branco seco\n"
            "2 colheres de sopa de manteiga\n"
            "80 g de queijo parmesão ralado\n"
            "2 colheres de sopa de azeite\n"
            "Tomilho fresco a gosto\n"
            "Sal e pimenta-do-reino a gosto"
        ),
        "modo_preparo": (
            "Prepare os cogumelos: Limpe os cogumelos e corte os maiores em fatias. Aqueça o azeite em uma frigideira e doure-os. Tempere com sal e pimenta e reserve.\n"
            "Refogue os ingredientes: Em uma panela, derreta uma colher de manteiga. Acrescente a cebola e o alho e refogue até ficarem macios. Adicione o arroz e misture por aproximadamente um minuto.\n"
            "Acrescente o vinho: Coloque o vinho branco e mexa até que o líquido evapore quase completamente, envolvendo os grãos.\n"
            "Cozinhe o arroz: Acrescente uma concha de caldo quente por vez, mexendo com frequência. Quando o líquido estiver quase absorvido, adicione mais caldo. Repita até o arroz ficar al dente e cremoso.\n"
            "Finalize o risoto: Misture os cogumelos reservados, o restante da manteiga e o parmesão. Ajuste o sal e a pimenta e finalize com tomilho fresco.\n"
            "Sirva imediatamente: Distribua o risoto em pratos aquecidos e finalize com um pouco de parmesão e tomilho. Sirva logo após o preparo."
        ),
        "dica_chef": "Mantenha o caldo aquecido durante todo o preparo e acrescente aos poucos. Assim, o arroz cozinha de maneira uniforme e ganha uma textura cremosa.",
    },
    {
        "secao": "selecao",
        "categoria": "Pratos Principais",
        "titulo": "Filé Mignon ao Molho de Vinho",
        "descricao": "Carne macia acompanhada de um molho encorpado e aromático.",
        "tempo_preparo": 20,
        "tempo_cozimento": "25 minutos",
        "rendimento": "2 porções",
        "imagem_local": "/pratos/File_Mignon_ao_Molho_de_Vinho.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1558030006-450675393462?w=800",
        "ingredientes": "400 g de filé mignon\n200 ml de vinho tinto seco\n200 ml de caldo de carne\n1 colher (sopa) de manteiga gelada\nAlecrim, sal e pimenta-do-reino",
        "modo_preparo": "Sele a carne: Doure o filé em fogo alto com azeite e manteiga por 3 minutos de cada lado.\nReduza o molho: Na mesma panela, adicione o vinho tinto e o caldo de carne até encorpar.\nFinalize: Desligue o fogo, incorpore a manteiga gelada e sirva sobre o filé.",
        "dica_chef": "Use um vinho tinto seco de boa qualidade, pois ele concentra todo o sabor no molho.",
    },
    {
        "secao": "selecao",
        "categoria": "Sobremesas",
        "titulo": "Bolo de Chocolate",
        "descricao": "Massa fofinha e úmida de cacau com cobertura cremosa de chocolate meio amargo.",
        "tempo_preparo": 20,
        "tempo_cozimento": "40 minutos",
        "rendimento": "8 porções",
        "imagem_local": "/pratos/Bolo_de_Chocolate.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800",
        "ingredientes": (
            "3 ovos\n"
            "1 xícara (chá) de açúcar\n"
            "1/2 xícara (chá) de óleo ou manteiga derretida\n"
            "1 xícara (chá) de leite morno\n"
            "1/2 xícara (chá) de chocolate em pó 50% cacau\n"
            "2 xícaras (chá) de farinha de trigo peneirada\n"
            "1 colher (sopa) de fermento em pó\n"
            "200 g de chocolate meio amargo + 100 ml de creme de leite (para a cobertura)"
        ),
        "modo_preparo": (
            "Prepare a massa: Bata os ovos, o açúcar, o óleo e o leite até homogeneizar. Adicione o chocolate em pó e a farinha aos poucos, finalizando com o fermento.\n"
            "Asse o bolo: Despeje em uma forma untada e enfarinhada e leve ao forno preaquecido a 180 °C por cerca de 35 a 40 minutos.\n"
            "Finalize com a ganache: Derreta o chocolate meio amargo com o creme de leite, cubra o bolo ainda morno e sirva."
        ),
        "dica_chef": "Peneirar o chocolate em pó e a farinha deixa a massa muito mais leve e aerada.",
    },
    {
        "secao": "selecao",
        "categoria": "Frutos do Mar",
        "titulo": "Ceviche de Robalo",
        "descricao": "Peixe fresco marinado em temperos cítricos e ervas.",
        "tempo_preparo": 20,
        "tempo_cozimento": "0 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/ceviche_robalo.jpg",
        "imagem_url": "https://www.feinschmecker.de/uploads/media/jalag-fe-content-image/00/13580-Ceviche%20%283%29.png?v=1-0",
        "ingredientes": "500 g de filé de robalo fresco em cubos\nSuco de 4 limões-taiti\n1 cebola roxa fatiada bem fina\n1 pimenta dedo-de-moça sem sementes picada\nCoentro fresco e sal a gosto",
        "modo_preparo": "Tempere o peixe: Coloque os cubos de robalo gelados em uma tigela com sal.\nAdicione os cítricos: Junte o suco de limão, a cebola roxa e a pimenta.\nSirva fresco: Deixe marinar por 10 minutos na geladeira, finalize com coentro e sirva.",
        "dica_chef": "Mantenha a tigela bem gelada para preservar a firmeza e o frescor do robalo.",
    },
    {
        "secao": "selecao",
        "categoria": "Sobremesas",
        "titulo": "Mousse de Chocolate",
        "descricao": "Sobremesa cremosa com sabor intenso de chocolate.",
        "tempo_preparo": 20,
        "tempo_cozimento": "5 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Mousse_de_Chocolate.jpg",
        "imagem_url": "https://meltmeal.com/wp-content/uploads/2025/12/meryem.ben24_93682_a_fine_dining_dessert_featuring_a_glossy_d_026d0227-b12b-429b-88cb-bf1d2d44e63d_2.webp",
        "ingredientes": "200 g de chocolate meio amargo 70%\n3 ovos (claras e gemas separadas)\n2 colheres (sopa) de açúcar\n100 ml de creme de leite fresco",
        "modo_preparo": "Derreta o chocolate: Derreta o chocolate em banho-maria e misture o creme de leite.\nIncorpore os ovos: Junte as gemas peneiradas e depois envolva delicadamente as claras em neve.\nGele: Leve à geladeira por pelo menos 3 horas antes de servir.",
        "dica_chef": "Finalize com raspas de chocolate amargo e uma pitada sutil de flor de sal.",
    },
    {
        "secao": "selecao",
        "categoria": "Massas & Risotos",
        "titulo": "Nhoque com Sálvia",
        "descricao": "Massa macia com manteiga dourada e ervas aromáticas.",
        "tempo_preparo": 40,
        "tempo_cozimento": "10 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/nhoque_salvia.jpg",
        "imagem_url": "https://flavormonk.com/assets/images/1774297502787-bjnpygo8.webp",
        "ingredientes": "800 g de batata asterix cozida e espremida\n180 g de farinha de trigo\n1 gema de ovo\n80 g de manteiga\n15 folhas de sálvia fresca e parmesão ralado",
        "modo_preparo": "Faça a massa: Misture a batata morna com a gema, sal e a farinha aos poucos. Modele e corte os nhoques.\nCozinhe: Cozinhe em água fervente até subirem à superfície.\nDoure na manteiga: Salteie os nhoques na manteiga derretida com folhas de sálvia crocantes.",
        "dica_chef": "Asse as batatas com casca no forno em vez de cozinhar na água; a massa absorve menos farinha e fica muito mais leve.",
    },
    {
        "secao": "selecao",
        "categoria": "Pratos Principais",
        "titulo": "Costelinha Laqueada",
        "descricao": "Carne suculenta com cobertura brilhante e agridoce.",
        "tempo_preparo": 20,
        "tempo_cozimento": "90 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Costelinha_Laqueada.jpg",
        "imagem_url": "https://images.squarespace-cdn.com/content/v1/5a3313b6ace8643e5c97d13d/1550121572954-WS903E6O5N0KIM64VI0E/ke17ZwdGBToddI8pDm48kLkXF2pIyv_F2eUT9F60jBl7gQa3H78H3Y0txjaiv_0fDoOvxcdMmMKkDsyUqMSsMWxHk725yiiHCCLfrh8O1z4YTzHvnKhyp6Da-NYroOW3ZGjoBKy3azqku80C789l0iyqMbMesKd95J-X4EagrgU9L3Sa3U8cogeb0tjXbfawd0urKshkc5MgdBeJmALQKw/Roys%2BKaanapali%2B-%2BRibs.jpg",
        "ingredientes": "1,2 kg de costelinha suína\n4 colheres (sopa) de mel\n3 colheres (sopa) de molho shoyu\n2 dentes de alho, gengibre ralado e suco de 1 laranja",
        "modo_preparo": "Asse lentamente: Tempere a costelinha e asse coberta com papel-alumínio a 180 °C por 1h15.\nPrepare o glacê: Reduza o mel, shoyu, laranja e gengibre até engrossar.\nLaqueie: Pincele a calda sobre a carne e volte ao forno descoberto por 15 minutos até dourar.",
        "dica_chef": "Pincele o molho duas vezes nos minutos finais para criar um brilho intenso.",
    },
    {
        "secao": "selecao",
        "categoria": "Frutos do Mar",
        "titulo": "Salada de Polvo",
        "descricao": "Polvo macio com vegetais frescos, azeite e ervas.",
        "tempo_preparo": 25,
        "tempo_cozimento": "45 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Salada_de_Polvo.jpg",
        "imagem_url": "https://static.slobodnadalmacija.hr/images/slike/2024/12/24/k_28540395_640.jpg",
        "ingredientes": "1 polvo limpo (cerca de 1 kg)\n200 g de batatas bolinha cozidas\n1 cebola roxa, pimentão amarelo e salsinha picada\nAzeite extra virgem e vinagre de vinho branco",
        "modo_preparo": "Cozinhe o polvo: Cozinhe o polvo em água fervente com 1 cebola e louro por cerca de 40 minutos até ficar macio.\nCorte: Deixe esfriar e corte os tentáculos em rodelas.\nTempere: Misture com as batatas, vegetais, azeite generoso, vinagre e ervas.",
        "dica_chef": "Deixe a salada descansar 30 minutos na geladeira para apurar os sabores.",
    },
    {
        "secao": "selecao",
        "categoria": "Massas & Risotos",
        "titulo": "Pão Sourdough",
        "descricao": "Pão artesanal de fermentação natural, com casca crocante.",
        "tempo_preparo": 45,
        "tempo_cozimento": "40 minutos",
        "rendimento": "1 pão grande",
        "imagem_local": "/pratos/Pao_Sourdough.jpg",
        "imagem_url": "https://www.thepetitparis.ca/cdn/shop/collections/Artisan-sourdough-bread.jpg?v=1672461907",
        "ingredientes": "500 g de farinha de trigo forte\n350 ml de água filtrada\n100 g de levain ativo\n10 g de sal marinho",
        "modo_preparo": "Autólise e dobra: Misture farinha e água, junte o levain e o sal, fazendo dobras a cada 30 minutos por 3 horas.\nFermentação fria: Modele e deixe fermentar na geladeira por 12 horas.\nAsse: Asse em panela de ferro pré-aquecida a 240 °C por 20 min tampado e 20 min destampado.",
        "dica_chef": "Aguarde o pão esfriar completamente sobre uma grade antes de cortar para manter o miolo úmido.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Frutos do Mar",
        "titulo": "Camarões com Ervas",
        "descricao": "Camarões delicados acompanhados de limão e temperos aromáticos.",
        "tempo_preparo": 15,
        "tempo_cozimento": "8 minutos",
        "rendimento": "3 porções",
        "imagem_local": "/pratos/Camaroes_com_Ervas.jpg",
        "imagem_url": "https://static.tildacdn.one/tild3234-3934-4235-b335-306232633162/City212029.png",
        "ingredientes": "500 g de camarões grandes limpos\n3 dentes de alho picados\nAzeite, raspas de limão-siciliano, tomilho e salsinha",
        "modo_preparo": "Aqueça o azeite: Salteie o alho rapidamente sem deixar queimar.\nGrelhe os camarões: Adicione os camarões em fogo alto por 2 minutos de cada lado.\nFinalize: Desligue o fogo, junte as ervas frescas e as raspas de limão.",
        "dica_chef": "Não cozinhe demais os camarões para que não percam a suculência.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Pratos Principais",
        "titulo": "Carré de Cordeiro com Ervas",
        "descricao": "Carré de cordeiro assado com crosta de ervas frescas e purê de batatas cremoso.",
        "tempo_preparo": 35,
        "tempo_cozimento": "25 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Carre_de_Cordeiro_com_Ervas.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1544025162-d76694265947?w=800",
        "ingredientes": (
            "1 carré de cordeiro com aproximadamente 800 g\n"
            "3 dentes de alho amassados\n"
            "2 colheres de sopa de azeite\n"
            "2 ramos de alecrim\n"
            "2 ramos de tomilho\n"
            "Sal e pimenta-do-reino a gosto\n"
            "1 colher de sopa de manteiga\n"
            "500 g de batatas (para o purê)\n"
            "100 ml de creme de leite\n"
            "2 colheres de sopa de manteiga (para o purê)\n"
            "Algumas gotas de azeite trufado (opcional)"
        ),
        "modo_preparo": (
            "Tempere a carne: Misture o alho, o azeite, o alecrim, o tomilho, o sal e a pimenta. Espalhe sobre o carré e deixe descansar por aproximadamente 30 minutos na geladeira.\n"
            "Sele o cordeiro: Aqueça uma frigideira e coloque a manteiga. Doure a carne por todos os lados, principalmente a parte externa, para criar uma crosta saborosa.\n"
            "Asse: Transfira o carré para uma assadeira e leve ao forno preaquecido a 200 °C por aproximadamente 15 a 25 minutos, dependendo do ponto desejado e da espessura da peça.\n"
            "Prepare o purê: Descasque as batatas, corte em pedaços e cozinhe em água até ficarem bem macias.\n"
            "Deixe cremoso: Escorra as batatas e amasse ainda quentes. Acrescente a manteiga e o creme de leite aos poucos, mexendo até obter uma textura lisa.\n"
            "Finalize: Ajuste o sal e acrescente algumas gotas de azeite trufado, se desejar.\n"
            "Monte o prato: Deixe a carne descansar por cerca de 5 a 10 minutos antes de cortar. Sirva sobre ou ao lado do purê e finalize com ervas frescas."
        ),
        "dica_chef": "Para uma apresentação sofisticada, corte o carré entre os ossos e organize as costeletas sobre o purê. Finalize com um fio do molho formado na assadeira.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Sobremesas",
        "titulo": "Tiramisù Clássico",
        "descricao": "Camadas delicadas de café, creme e cacau.",
        "tempo_preparo": 30,
        "tempo_cozimento": "0 minutos",
        "rendimento": "6 porções",
        "imagem_local": "/pratos/Tiramisu_Classico.jpg",
        "imagem_url": "https://img.japanyokoso.com/pac_dir/spot/2025/L09489_A_01_mjm.jpg",
        "ingredientes": "300 g de queijo mascarpone\n3 gemas e 80 g de açúcar\n200 g de biscoito champanhe\n1 xícara de café expresso frio e cacau em pó",
        "modo_preparo": "Prepare o creme: Bata as gemas com açúcar e incorpore o mascarpone delicadamente.\nMonte as camadas: Umedeça rapidamente os biscoitos no café e intercale com o creme.\nFinalize: Gele por 4 horas e polvilhe cacau em pó na hora de servir.",
        "dica_chef": "Use café expresso sem açúcar para equilibrar a doçura do creme.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Sobremesas",
        "titulo": "Crème Brûlée",
        "descricao": "Creme de baunilha com uma fina camada caramelizada.",
        "tempo_preparo": 20,
        "tempo_cozimento": "40 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/creme_brulee.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1470124182917-cc6e71b22ecc?w=800",
        "ingredientes": "500 ml de creme de leite fresco\n5 gemas\n80 g de açúcar + açúcar extra para caramelizar\n1 fava de baunilha",
        "modo_preparo": "Infusione: Aqueça o creme de leite com a baunilha. Misture às gemas batidas com açúcar.\nAsse em banho-maria: Distribua em ramequins e asse a 150 °C por 40 minutos.\nCaramelize: Após gelar, polvilhe açúcar e queime com maçarico.",
        "dica_chef": "O centro do creme deve sair do forno ainda levemente tremulante.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Massas & Risotos",
        "titulo": "Ravioli de Ricota e Espinafre",
        "descricao": "Massa fresca recheada com creme de ricota, espinafre e manteiga de ervas.",
        "tempo_preparo": 40,
        "tempo_cozimento": "10 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/ravioli_ricota_espinafre.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1587740908075-9e245070dfaa?w=800",
        "ingredientes": "400 g de massa fresca para ravioli\n250 g de ricota fresca amassada\n1 maço de espinafre refogado e picado\n50 g de parmesão, noz-moscada, manteiga e sálvia",
        "modo_preparo": "Prepare o recheio: Misture a ricota, o espinafre bem escorrido, o parmesão e noz-moscada.\nModele: Recheie a massa fresca e feche bem as bordas.\nCozinhe e sirva: Cozinhe em água salgada por 4 minutos e envolva na manteiga aromatizada.",
        "dica_chef": "Esprema bem o espinafre depois de refogar para o recheio ficar firme e cremoso.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Frutos do Mar",
        "titulo": "Salmão ao Molho de Maracujá",
        "descricao": "Filé de salmão grelhado com molho agridoce de maracujá e legumes salteados.",
        "tempo_preparo": 20,
        "tempo_cozimento": "15 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Salmao_ao_Molho_de_Maracuja.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=800",
        "ingredientes": (
            "4 filés de salmão de aproximadamente 150 g cada\n"
            "1 colher de sopa de azeite\n"
            "Sal e pimenta-do-reino a gosto\n"
            "Suco de meio limão\n"
            "Polpa de 2 maracujás\n"
            "2 colheres de sopa de mel\n"
            "1 colher de sopa de mostarda Dijon\n"
            "1 colher de sopa de manteiga\n"
            "1 dente de alho picado\n"
            "50 ml de água\n"
            "1 abobrinha, 1 cenoura, 1 xícara de brócolis e tomates-cereja a gosto"
        ),
        "modo_preparo": (
            "Tempere o salmão: Coloque os filés em um recipiente e tempere com sal, pimenta-do-reino e suco de limão. Deixe descansar por aproximadamente 10 minutos.\n"
            "Prepare o molho: Em uma panela pequena, derreta a manteiga e refogue o alho rapidamente. Acrescente a polpa de maracujá, o mel, a mostarda e a água.\n"
            "Reduza o molho: Mantenha em fogo baixo por aproximadamente 5 a 8 minutos, mexendo ocasionalmente, até adquirir uma consistência levemente encorpada. Reserve.\n"
            "Prepare os legumes: Corte a abobrinha e a cenoura em pedaços uniformes. Cozinhe rapidamente o brócolis em água fervente e escorra.\n"
            "Salteie os legumes: Aqueça um fio de azeite em uma frigideira. Acrescente a cenoura, a abobrinha, o brócolis e os tomates-cereja. Tempere com sal e cozinhe até ficarem macios, mas ainda firmes.\n"
            "Grelhe o salmão: Aqueça uma frigideira com azeite. Coloque os filés e doure por aproximadamente 3 a 4 minutos de cada lado, ajustando o tempo conforme a espessura, até atingir o cozimento adequado.\n"
            "Monte o prato: Disponha os legumes ao lado do salmão e finalize com o molho de maracujá. Se desejar, acrescente algumas sementes da fruta para decorar."
        ),
        "dica_chef": "Não deixe o molho ferver intensamente. O cozimento suave ajuda a preservar o sabor do maracujá e evita que o mel caramelize demais.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Pratos Principais",
        "titulo": "Polenta Cremosa com Ragu",
        "descricao": "Polenta aveludada coberta com molho de carne encorpado.",
        "tempo_preparo": 20,
        "tempo_cozimento": "50 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/polenta_ragu.jpg",
        "imagem_url": "https://espaconatelie.com.br/wp-content/uploads/2025/04/polenta-cremosa-pronta.jpg",
        "ingredientes": "250 g de fubá mimoso\n1,2 L de caldo de legumes\n500 g de carne bovina desfiada\n400 g de tomate pelado, cebola, alho, manteiga e parmesão",
        "modo_preparo": "Prepare o ragu: Cozinhe a carne com tomate pelado, cebola e alho por 45 minutos.\nCozinhe a polenta: Mexa o fubá no caldo fervente até engrossar, finalizando com manteiga e parmesão.\nSirva: Disponha a polenta nos pratos e cubra com o ragu quente.",
        "dica_chef": "Finalize com folhas de manjericão fresco.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Sobremesas",
        "titulo": "Pera ao Vinho",
        "descricao": "Pera cozida no vinho tinto com canela e especiarias.",
        "tempo_preparo": 15,
        "tempo_cozimento": "30 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Pera_ao_Vinho.jpg",
        "imagem_url": "https://sirop-de-liege.com/files/uploads/2026/05/poire-au-vin-rouge-sirop-liege.png",
        "ingredientes": "4 peras firmes descascadas\n500 ml de vinho tinto seco\n120 g de açúcar mascavo\n2 paus de canela, cravos e casca de laranja",
        "modo_preparo": "Ferva a calda: Leve o vinho, o açúcar e as especiarias ao fogo.\nCozinhe as peras: Mergulhe as peras e cozinhe em fogo baixo por 25 minutos.\nReduza: Retire as peras, reduza a calda por 10 minutos e sirva por cima.",
        "dica_chef": "Sirva morna com creme batido ou sorvete de baunilha.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Pratos Principais",
        "titulo": "Creme de Mandioquinha",
        "descricao": "Creme aveludado de mandioquinha finalizado com ervas frescas.",
        "tempo_preparo": 15,
        "tempo_cozimento": "25 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Creme_de_Mandioquinha.jpg",
        "imagem_url": "https://cheffelipeoria.com.br/cdn/shop/files/42faa1fc133e967e303598a1aca3d845.jpg?v=1729826949",
        "ingredientes": "600 g de mandioquinha descascada\n1 alho-poró fatiado\n800 ml de caldo de legumes\n100 ml de creme de leite fresco, noz-moscada e ervas",
        "modo_preparo": "Refogue: Refogue o alho-poró na manteiga, junte a mandioquinha e o caldo.\nBata o creme: Cozinhe até amaciar e bata no liquidificador.\nFinalize: Volte ao fogo com creme de leite, sal e noz-moscada.",
        "dica_chef": "Decore com cebolinha fresca picada e um fio de azeite.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Sobremesas",
        "titulo": "Torta de Frutas Vermelhas",
        "descricao": "Massa amanteigada crocante recheada com creme de baunilha e frutas vermelhas frescas.",
        "sobre_prato_titulo": "Frescor, crocância e doçura equilibrada",
        "sobre_prato": (
            "A combinação da massa sablée dourada com o creme suave de baunilha e a acidez natural "
            "das frutas vermelhas cria uma sobremesa leve, vistosa e perfeita para encerrar uma refeição especial."
        ),
        "tempo_preparo": 35,
        "tempo_cozimento": "25 minutos",
        "rendimento": "8 porções",
        "imagem_local": "/pratos/Torta_de_Frutas_Vermelhas.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1771556621626-353ce8ecb5e9?auto=format&fit=crop&fm=jpg&ixlib=rb-4.1.0&q=60&w=3000",
        "ingredientes": (
            "200 g de farinha de trigo\n"
            "100 g de manteiga gelada em cubos\n"
            "60 g de açúcar de confeiteiro\n"
            "1 gema de ovo\n"
            "400 ml de leite integral\n"
            "3 gemas, 80 g de açúcar e 35 g de amido de milho (para o creme)\n"
            "1 colher (chá) de extrato de baunilha\n"
            "300 g de frutas vermelhas variadas (morangos, amoras, framboesas e mirtilos)"
        ),
        "modo_preparo": (
            "Prepare a massa: Misture a farinha, o açúcar e a manteiga gelada com a ponta dos dedos até formar uma farofa úmida. Junte a gema, forme uma bola e leve à geladeira por 20 minutos.\n"
            "Asse a base: Abra a massa em uma forma de fundo removível, fure com um garfo e asse a 180 °C por cerca de 20 a 25 minutos até dourar. Deixe esfriar.\n"
            "Faça o creme de baunilha: Aqueça o leite com a baunilha. À parte, misture as gemas, o açúcar e o amido; junte o leite morno e volte ao fogo baixo mexendo até engrossar.\n"
            "Monte a torta: Espalhe o creme já frio sobre a base assada, decore com as frutas vermelhas frescas e mantenha refrigerada até servir."
        ),
        "dica_chef": "Cubra o creme com plástico filme em contato enquanto esfria para evitar a formação de película.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Massas & Risotos",
        "titulo": "Risoto de Limão Siciliano",
        "descricao": "Arroz arbóreo cremoso com toque cítrico de limão-siciliano e parmesão.",
        "tempo_preparo": 15,
        "tempo_cozimento": "25 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Risoto_de_Limao_Siciliano.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1476124369491-e7addf5db371?w=800",
        "ingredientes": "320 g de arroz arbóreo\n1 litro de caldo de legumes quente\nRaspas e suco de 1 limão-siciliano\n80 g de parmesão ralado e 2 colheres (sopa) de manteiga",
        "modo_preparo": "Refogue o arroz: Doure a cebola na manteiga e envolva os grãos de arroz.\nCozinhe aos poucos: Adicione o caldo quente concha por concha até ficar al dente.\nFinalize: Desligue o fogo e misture manteiga, parmesão e o limão-siciliano.",
        "dica_chef": "Adicione as raspas do limão apenas no final para manter o aroma fresco.",
    },
    {
        "secao": "mais_sabores",
        "categoria": "Sobremesas",
        "titulo": "Petit Gâteau de Chocolate",
        "descricao": "Bolinho quente de chocolate meio amargo com casca delicada e interior cremoso.",
        "tempo_preparo": 15,
        "tempo_cozimento": "10 minutos",
        "rendimento": "4 porções",
        "imagem_local": "/pratos/Petit_Gateau_de_Chocolate.jpg",
        "imagem_url": "https://images.unsplash.com/photo-1624353365286-3f8d62daad51?w=800",
        "ingredientes": (
            "200 g de chocolate meio amargo picado\n"
            "100 g de manteiga sem sal\n"
            "2 ovos inteiros + 2 gemas\n"
            "80 g de açúcar\n"
            "40 g de farinha de trigo peneirada\n"
            "Sorvete de creme ou baunilha para acompanhar"
        ),
        "modo_preparo": (
            "Derreta o chocolate: Derreta o chocolate com a manteiga em banho-maria até ficar liso e reserve para amornar.\n"
            "Bata os ovos: Misture os ovos, as gemas e o açúcar até obter um creme claro.\n"
            "Incorpore a massa: Junte o chocolate derretido e adicione a farinha de trigo delicadamente.\n"
            "Asse rapidamente: Distribua em forminhas untadas e enfarinhadas e asse a 200 °C por 8 a 10 minutos.\n"
            "Sirva imediatamente: Desenforme ainda quente e sirva ao lado de uma bola de sorvete."
        ),
        "dica_chef": "Não ultrapasse 10 minutos de forno para garantir que o centro permaneça bem cremoso.",
    },
]


def construir_receitas_view(page: ft.Page, sessao: dict) -> ft.Control:
    reg_ctrl = RegistroController(sessao)
    cat_ctrl = CategoriaController(sessao)

    container_principal = ft.Column(spacing=45)
    lista_receitas_comunidade = ft.ResponsiveRow(spacing=24, run_spacing=24)
    lista_receitas_usuario = ft.ResponsiveRow(spacing=24, run_spacing=24)

    filtro_categoria = ft.Dropdown(
        label="Filtrar por categoria",
        width=250,
        bgcolor=COR_CARD,
        border_color=COR_BORDA,
        options=[ft.dropdown.Option("TODAS", "Todas as categorias")],
        value="TODAS",
    )

    def criar_placeholder_imagem(titulo: str, altura: int, largura: float | int = float("inf")) -> ft.Container:
        return ft.Container(
            width=largura,
            height=altura,
            bgcolor=COR_BEGE_SECAO,
            padding=16,
            alignment=ft.Alignment(0, 0),
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=6,
                controls=[
                    ft.Text("SABOR TERRA", size=10, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        titulo,
                        font_family="Georgia",
                        size=18,
                        color=COR_MARROM_ESCURO,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
            ),
        )

    def abrir_pagina_receita(receita: dict):
        img_url = resolver_imagem_receita(receita)
        fallback_detalhe = criar_placeholder_imagem(receita["titulo"], altura=310, largura=680)
        img_bloco = (
            ft.Container(
                alignment=ft.Alignment(0, 0),
                border_radius=4,
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.Image(
                    src=img_url,
                    width=680,
                    height=310,
                    fit=ft.BoxFit.COVER,
                    error_content=fallback_detalhe,
                ),
            )
            if img_url
            else fallback_detalhe
        )

        autor = receita.get("autor_nome")
        subtitulo_topo = (
            f"RECEITA DA COMUNIDADE • POSTADO POR {autor.upper()}"
            if autor
            else "SELEÇÃO ESPECIAL • SABOR TERRA"
        )

        linhas_ing = [l.strip() for l in receita.get("ingredientes", "").split("\n") if l.strip()]
        itens_ingredientes = [
            ft.Container(
                padding=ft.Padding.symmetric(vertical=11),
                border=ft.Border.only(bottom=ft.BorderSide(1, "#d8cbbd")),
                content=ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    spacing=10,
                    controls=[
                        ft.Text("✦", color=COR_BRONZE, size=12),
                        ft.Text(linha, color=COR_TEXTO_MEDIO, size=14, expand=True),
                    ],
                ),
            )
            for linha in linhas_ing
        ]

        dica_texto = receita.get("dica_chef", "").strip()
        bloco_dica = (
            ft.Container(
                margin=ft.Margin.only(top=24),
                padding=20,
                bgcolor=COR_BEGE_DICA,
                border=ft.Border.only(left=ft.BorderSide(3, COR_BRONZE)),
                content=ft.Column(
                    spacing=8,
                    controls=[
                        ft.Text("Dica especial", font_family="Georgia", size=16, color=COR_MARROM_ESCURO),
                        ft.Text(dica_texto, color=COR_TEXTO_MEDIO, size=13),
                    ],
                ),
            )
            if dica_texto
            else ft.Container()
        )

        coluna_ingredientes = ft.Container(
            col={"xs": 12, "md": 5},
            bgcolor=COR_BEGE_SECAO,
            padding=28,
            border_radius=4,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("INGREDIENTES", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                    ft.Text("O que você vai precisar", font_family="Georgia", size=22, color=COR_MARROM_ESCURO),
                    ft.Column(spacing=0, controls=itens_ingredientes),
                    bloco_dica,
                ],
            ),
        )

        linhas_prep = [l.strip() for l in receita.get("modo_preparo", "").split("\n") if l.strip()]
        itens_preparo = []
        for idx, etapa in enumerate(linhas_prep, start=1):
            if ":" in etapa:
                titulo_etapa, desc_etapa = etapa.split(":", 1)
            else:
                titulo_etapa, desc_etapa = f"Etapa {idx:02d}", etapa

            itens_preparo.append(
                ft.Container(
                    padding=ft.Padding.symmetric(vertical=20),
                    border=ft.Border.only(bottom=ft.BorderSide(1, COR_BORDA)),
                    content=ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.START,
                        spacing=18,
                        controls=[
                            ft.Container(
                                width=38,
                                height=38,
                                border_radius=19,
                                bgcolor=COR_MARROM_BOTAO,
                                alignment=ft.Alignment(0, 0),
                                content=ft.Text(f"{idx:02d}", color="#fffdf9", size=12, weight=ft.FontWeight.BOLD),
                            ),
                            ft.Column(
                                expand=True,
                                spacing=6,
                                controls=[
                                    ft.Text(titulo_etapa.strip(), font_family="Georgia", size=16, color=COR_MARROM_ESCURO),
                                    ft.Text(desc_etapa.strip(), size=14, color=COR_TEXTO_SUAVE),
                                ],
                            ),
                        ],
                    ),
                )
            )

        coluna_preparo = ft.Container(
            col={"xs": 12, "md": 7},
            padding=ft.Padding.only(left=12),
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("MODO DE PREPARO", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                    ft.Text("Como preparar", font_family="Georgia", size=22, color=COR_MARROM_ESCURO),
                    ft.Column(spacing=0, controls=itens_preparo),
                ],
            ),
        )

        sobre_titulo = receita.get("sobre_prato_titulo", "Delicadeza e sabor em harmonia")
        sobre_texto = receita.get(
            "sobre_prato",
            "Preparado com ingredientes selecionados e técnicas cuidadosas para valorizar cada aroma e textura à mesa.",
        )

        pagina_detalhe = ft.Column(
            spacing=28,
            controls=[
                ft.Container(
                    padding=ft.Padding.only(top=8, bottom=8),
                    ink=True,
                    on_click=lambda _: mostrar_catalogo(),
                    content=ft.Text("← Voltar para as receitas", color="#8b694c", size=13, weight=ft.FontWeight.W_500),
                ),
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=14,
                        controls=[
                            ft.Text(subtitulo_topo, size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                            ft.Text(receita["titulo"], font_family="Georgia", size=32, color=COR_MARROM_ESCURO, text_align=ft.TextAlign.CENTER),
                            ft.Container(
                                width=700,
                                content=ft.Text(receita["descricao"], size=15, color=COR_TEXTO_SUAVE, text_align=ft.TextAlign.CENTER),
                            ),
                            img_bloco,
                            ft.Container(
                                width=760,
                                padding=ft.Padding.symmetric(vertical=20),
                                border=ft.Border.symmetric(horizontal=ft.BorderSide(1, COR_BORDA)),
                                content=ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_AROUND,
                                    controls=[
                                        ft.Column(
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                            controls=[
                                                ft.Text("PREPARO", size=10, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                                ft.Text(f"{receita.get('tempo_preparo', 25)} minutos", font_family="Georgia", size=14, color=COR_MARROM_ESCURO),
                                            ],
                                        ),
                                        ft.Column(
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                            controls=[
                                                ft.Text("COZIMENTO", size=10, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                                ft.Text(receita.get("tempo_cozimento", "30 minutos"), font_family="Georgia", size=14, color=COR_MARROM_ESCURO),
                                            ],
                                        ),
                                        ft.Column(
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                            controls=[
                                                ft.Text("RENDIMENTO", size=10, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                                ft.Text(receita.get("rendimento", "4 porções"), font_family="Georgia", size=14, color=COR_MARROM_ESCURO),
                                            ],
                                        ),
                                    ],
                                ),
                            ),
                        ],
                    ),
                ),
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    padding=ft.Padding.symmetric(vertical=24, horizontal=20),
                    border=ft.Border.only(bottom=ft.BorderSide(1, COR_BORDA)),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=12,
                        controls=[
                            ft.Text("SOBRE O PRATO", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                            ft.Text(sobre_titulo, font_family="Georgia", size=24, color=COR_MARROM_ESCURO),
                            ft.Container(
                                width=720,
                                content=ft.Text(sobre_texto, size=14, color=COR_TEXTO_SUAVE, text_align=ft.TextAlign.CENTER),
                            ),
                        ],
                    ),
                ),
                ft.ResponsiveRow(
                    spacing=32,
                    run_spacing=28,
                    controls=[coluna_ingredientes, coluna_preparo],
                ),
                ft.Container(
                    margin=ft.Margin.only(top=24),
                    padding=40,
                    bgcolor=COR_BEGE_SECAO,
                    border_radius=4,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=14,
                        controls=[
                            ft.Text("SABOR TERRA", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                            ft.Text("Um prato para momentos especiais", font_family="Georgia", size=24, color=COR_MARROM_ESCURO),
                            ft.Container(
                                width=620,
                                content=ft.Text(
                                    "Sirva ainda quente e valorize a apresentação dos ingredientes. "
                                    "O resultado é uma combinação equilibrada de aromas, texturas e sabores.",
                                    size=14,
                                    color=COR_TEXTO_SUAVE,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ),
                            botao_terracota("Conhecer outras receitas", lambda _: mostrar_catalogo()),
                        ],
                    ),
                ),
            ],
        )

        container_principal.controls.clear()
        container_principal.controls.append(pagina_detalhe)
        page.update()

    def abrir_formulario_receita(receita_existente: dict | None = None):
        ok_cat, categorias = cat_ctrl.listar()
        if not ok_cat or not categorias:
            mostrar_aviso(page, "Crie pelo menos uma categoria na aba 'Sugestões' antes de adicionar receitas.", erro=True)
            return

        editando = receita_existente is not None
        dd_cat = ft.Dropdown(
            label="Categoria Gastronômica",
            options=[ft.dropdown.Option(c["id"], c["nome"]) for c in categorias],
            value=receita_existente["categoria_id"] if editando else categorias[0]["id"],
            border_color=COR_BORDA,
        )
        tf_titulo = ft.TextField(label="Nome da Receita", value=receita_existente["titulo"] if editando else "", border_color=COR_BORDA)
        tf_desc = ft.TextField(label="Descrição curta", value=receita_existente["descricao"] if editando else "", border_color=COR_BORDA)
        tf_tempo = ft.TextField(label="Tempo de preparo (min)", value=str(receita_existente["tempo_preparo"]) if editando else "30", width=210, border_color=COR_BORDA)
        tf_rend = ft.TextField(label="Rendimento", value=receita_existente["rendimento"] if editando else "4 porções", width=210, border_color=COR_BORDA)
        tf_img = ft.TextField(
            label="Link da Foto (opcional, https://...)",
            value=receita_existente.get("imagem_url", "") if editando else "",
            border_color=COR_BORDA,
        )
        tf_ing = ft.TextField(label="Ingredientes (um por linha)", value=receita_existente["ingredientes"] if editando else "", multiline=True, min_lines=4, max_lines=6, border_color=COR_BORDA)
        tf_prep = ft.TextField(label="Modo de Preparo (etapas, uma por linha)", value=receita_existente["modo_preparo"] if editando else "", multiline=True, min_lines=4, max_lines=6, border_color=COR_BORDA)
        tf_dica = ft.TextField(label="Dica especial do Chef (opcional)", value=receita_existente.get("dica_chef", "") if editando else "", border_color=COR_BORDA)

        def salvar(_):
            if editando:
                ok, msg = reg_ctrl.atualizar(
                    receita_existente["id"], dd_cat.value, tf_titulo.value, tf_desc.value,
                    tf_tempo.value, tf_rend.value, tf_ing.value, tf_prep.value, tf_dica.value, tf_img.value
                )
            else:
                ok, msg = reg_ctrl.criar(
                    dd_cat.value, tf_titulo.value, tf_desc.value,
                    tf_tempo.value, tf_rend.value, tf_ing.value, tf_prep.value, tf_dica.value, tf_img.value
                )
            mostrar_aviso(page, msg, erro=not ok)
            if ok:
                page.pop_dialog()
                carregar_dados_usuario()

        dlg = ft.AlertDialog(
            modal=True,
            bgcolor=COR_CARD,
            title=ft.Text(
                "Editar Receita" if editando else "Nova Receita no Livro Sabor Terra",
                font_family="Georgia",
                color=COR_MARROM_ESCURO,
            ),
            content=ft.Container(
                width=550,
                height=470,
                content=ft.Column(
                    scroll=ft.ScrollMode.AUTO,
                    spacing=12,
                    controls=[dd_cat, tf_titulo, tf_desc, ft.Row(spacing=12, controls=[tf_tempo, tf_rend]), tf_img, tf_ing, tf_prep, tf_dica],
                ),
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda _: page.pop_dialog()),
                botao_terracota("Salvar Receita", salvar),
            ],
        )
        page.show_dialog(dlg)

    def criar_card_receita(item: dict, editavel: bool = False, mostrar_autor: bool = False) -> ft.Control:
        cat_nome = (
            item.get("categorias", {}).get("nome")
            if isinstance(item.get("categorias"), dict)
            else item.get("categoria", "Sabor Terra")
        )
        item_completo = {**item, "categoria": cat_nome}

        img_url = resolver_imagem_receita(item)
        fallback_card = criar_placeholder_imagem(item["titulo"], altura=195)
        topo_card = (
            ft.Image(
                src=img_url,
                height=195,
                width=float("inf"),
                fit=ft.BoxFit.COVER,
                error_content=fallback_card,
            )
            if img_url
            else fallback_card
        )

        acoes = [
            botao_terracota("Ver receita", lambda _, r=item_completo: abrir_pagina_receita(r)),
        ]
        if editavel:
            acoes.append(botao_contorno("Editar", lambda _, r=item: abrir_formulario_receita(r)))
            acoes.append(
                botao_contorno(
                    "Excluir",
                    lambda _, r=item: confirmar_exclusao(
                        page,
                        "Excluir receita",
                        f"Deseja remover '{r['titulo']}' do seu livro?",
                        lambda: (reg_ctrl.excluir(r["id"]), carregar_dados_usuario()),
                    ),
                    cor_texto=COR_ERRO,
                )
            )

        info_superior = [
            ft.Text(
                item["titulo"],
                font_family="Georgia",
                size=18,
                color=COR_MARROM_ESCURO,
                max_lines=2,
                overflow=ft.TextOverflow.ELLIPSIS,
            ),
        ]

        if mostrar_autor:
            autor_nome = item.get("autor_nome") or "Chef da Comunidade"
            info_superior.append(
                ft.Text(
                    f"Postado por: {autor_nome}",
                    size=11,
                    color=COR_BRONZE,
                    weight=ft.FontWeight.BOLD,
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,
                )
            )

        info_superior.append(
            ft.Text(
                item["descricao"],
                size=13,
                color=COR_TEXTO_SUAVE,
                max_lines=3,
                overflow=ft.TextOverflow.ELLIPSIS,
            )
        )

        altura_corpo = 265 if (editavel or mostrar_autor) else 205

        return ft.Container(
            col={"xs": 12, "sm": 6, "md": 3},
            bgcolor=COR_CARD,
            border_radius=5,
            shadow=SOMBRA_CARD,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Column(
                spacing=0,
                controls=[
                    topo_card,
                    ft.Container(
                        height=altura_corpo,
                        padding=20,
                        content=ft.Column(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Column(spacing=6, controls=info_superior),
                                ft.Row(wrap=True, spacing=8, controls=acoes),
                            ],
                        ),
                    ),
                ],
            ),
        )

    def carregar_dados_usuario(_=None):
        ok_c, cats = cat_ctrl.listar()
        if ok_c:
            atual = filtro_categoria.value or "TODAS"
            filtro_categoria.options = [ft.dropdown.Option("TODAS", "Todas as categorias")] + [
                ft.dropdown.Option(c["id"], c["nome"]) for c in cats
            ]
            filtro_categoria.value = atual

        ok, dados = reg_ctrl.listar()
        lista_receitas_comunidade.controls.clear()
        lista_receitas_usuario.controls.clear()

        if not ok:
            mostrar_aviso(page, str(dados), erro=True)
        else:
            user_id_atual = sessao.get("user_id")

            # 1. Seção pública da comunidade (visível para TODOS os usuários)
            if not dados:
                lista_receitas_comunidade.controls.append(
                    ft.Container(
                        col=12,
                        padding=24,
                        bgcolor=COR_CARD,
                        border=ft.Border.all(1, COR_BORDA),
                        border_radius=5,
                        content=ft.Text(
                            "Nenhum usuário publicou receitas ainda. Publique a primeira no seu caderno abaixo!",
                            color=COR_TEXTO_SUAVE,
                        ),
                    )
                )
            else:
                for r in dados:
                    eh_dono = r.get("user_id") == user_id_atual
                    lista_receitas_comunidade.controls.append(
                        criar_card_receita(r, editavel=eh_dono, mostrar_autor=True)
                    )

            # 2. Caderno pessoal (somente as receitas do usuário logado)
            minhas_receitas = [
                r for r in dados
                if r.get("user_id") == user_id_atual
                and (filtro_categoria.value in (None, "TODAS") or r["categoria_id"] == filtro_categoria.value)
            ]
            if not minhas_receitas:
                lista_receitas_usuario.controls.append(
                    ft.Container(
                        col=12,
                        padding=24,
                        bgcolor=COR_CARD,
                        border=ft.Border.all(1, COR_BORDA),
                        border_radius=5,
                        content=ft.Text(
                            "Você ainda não cadastrou receitas próprias nesta categoria. Clique em '+ Nova Receita' para publicar.",
                            color=COR_TEXTO_SUAVE,
                        ),
                    )
                )
            else:
                for r in minhas_receitas:
                    lista_receitas_usuario.controls.append(
                        criar_card_receita(r, editavel=True, mostrar_autor=True)
                    )
        page.update()

    filtro_categoria.on_select = carregar_dados_usuario

    def mostrar_catalogo():
        apresentacao = ft.Container(
            alignment=ft.Alignment(0, 0),
            padding=ft.Padding.symmetric(vertical=36, horizontal=20),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
                controls=[
                    ft.Text("GASTRONOMIA COM ESSÊNCIA", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                    ft.Container(
                        width=780,
                        content=ft.Text(
                            "Sabores que encantam, experiências que permanecem.",
                            font_family="Georgia",
                            size=38,
                            color=COR_MARROM_ESCURO,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ),
                    ft.Container(
                        width=680,
                        content=ft.Text(
                            "Descubra receitas especiais que unem ingredientes naturais, "
                            "técnicas cuidadosas e apresentações sofisticadas.",
                            size=15,
                            color=COR_TEXTO_SUAVE,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ),
                ],
            ),
        )

        secao_selecao = ft.Column(
            spacing=24,
            controls=[
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                        controls=[
                            ft.Text("NOSSA SELEÇÃO", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                            ft.Text("Receitas especiais", font_family="Georgia", size=30, color=COR_MARROM_ESCURO),
                            ft.Text("Uma seleção de pratos para transformar qualquer ocasião.", size=14, color=COR_TEXTO_SUAVE),
                        ],
                    ),
                ),
                ft.ResponsiveRow(
                    spacing=22,
                    run_spacing=22,
                    controls=[criar_card_receita(r) for r in CATALOGO_SABOR_TERRA if r["secao"] == "selecao"],
                ),
            ],
        )

        cards_destaque = [
            ft.Container(
                col={"xs": 12, "md": 6},
                bgcolor=COR_CARD,
                border_radius=5,
                shadow=SOMBRA_CARD,
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.Column(
                    spacing=0,
                    controls=[
                        ft.Image(
                            src=resolver_imagem_receita(dest),
                            height=260,
                            width=float("inf"),
                            fit=ft.BoxFit.COVER,
                            error_content=criar_placeholder_imagem(dest["titulo"], altura=260),
                        ),
                        ft.Container(
                            height=210,
                            padding=26,
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Column(
                                        spacing=10,
                                        controls=[
                                            ft.Text("RECEITA EM DESTAQUE", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                            ft.Text(dest["titulo"], font_family="Georgia", size=24, color=COR_MARROM_ESCURO),
                                            ft.Text(dest["descricao"], size=14, color=COR_TEXTO_SUAVE, max_lines=3, overflow=ft.TextOverflow.ELLIPSIS),
                                        ],
                                    ),
                                    botao_terracota("Conhecer receita", lambda _, r=dest: abrir_pagina_receita(r)),
                                ],
                            ),
                        ),
                    ],
                ),
            )
            for dest in [r for r in CATALOGO_SABOR_TERRA if r["secao"] == "destaque"]
        ]

        secao_favoritas = ft.Container(
            bgcolor=COR_BEGE_SECAO,
            padding=ft.Padding.symmetric(horizontal=32, vertical=44),
            border_radius=6,
            content=ft.Column(
                spacing=28,
                controls=[
                    ft.Container(
                        alignment=ft.Alignment(0, 0),
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=8,
                            controls=[
                                ft.Text("AS FAVORITAS", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                ft.Text("Receitas mais procuradas", font_family="Georgia", size=30, color=COR_MARROM_ESCURO),
                                ft.Text("Dois clássicos especiais da nossa cozinha.", size=14, color=COR_TEXTO_SUAVE),
                            ],
                        ),
                    ),
                    ft.ResponsiveRow(spacing=28, run_spacing=24, controls=cards_destaque),
                ],
            ),
        )

        secao_mais_sabores = ft.Column(
            spacing=24,
            controls=[
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                        controls=[
                            ft.Text("MAIS SABORES", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                            ft.Text("Descubra outras receitas", font_family="Georgia", size=30, color=COR_MARROM_ESCURO),
                            ft.Text("Novas combinações para explorar a gastronomia.", size=14, color=COR_TEXTO_SUAVE),
                        ],
                    ),
                ),
                ft.ResponsiveRow(
                    spacing=22,
                    run_spacing=22,
                    controls=[criar_card_receita(r) for r in CATALOGO_SABOR_TERRA if r["secao"] == "mais_sabores"],
                ),
            ],
        )

        secao_comunidade = ft.Container(
            bgcolor=COR_BEGE_SECAO,
            padding=ft.Padding.symmetric(horizontal=28, vertical=36),
            border_radius=6,
            content=ft.Column(
                spacing=24,
                controls=[
                    ft.Row(
                        wrap=True,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Column(
                                spacing=6,
                                controls=[
                                    ft.Text("COMUNIDADE SABOR TERRA", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                    ft.Text("Receitas Compartilhadas pelos Usuários", font_family="Georgia", size=28, color=COR_MARROM_ESCURO),
                                    ft.Text("Explore criações enviadas pelos membros da nossa cozinha.", size=14, color=COR_TEXTO_SUAVE),
                                ],
                            ),
                            botao_terracota("+ Publicar Nova Receita", lambda _: abrir_formulario_receita(), escuro=True),
                        ],
                    ),
                    lista_receitas_comunidade,
                ],
            ),
        )

        secao_usuario = ft.Column(
            spacing=20,
            controls=[
                ft.Divider(color=COR_BORDA),
                ft.Row(
                    wrap=True,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("MEU CADERNO PESSOAL", size=11, color=COR_BRONZE, weight=ft.FontWeight.BOLD),
                                ft.Text("Minhas Receitas Salvas", font_family="Georgia", size=26, color=COR_MARROM_ESCURO),
                            ],
                        ),
                        ft.Row(
                            wrap=True,
                            spacing=12,
                            controls=[
                                filtro_categoria,
                                botao_terracota("+ Nova Receita", lambda _: abrir_formulario_receita()),
                            ],
                        ),
                    ],
                ),
                lista_receitas_usuario,
            ],
        )

        container_principal.controls.clear()
        container_principal.controls.extend([
            apresentacao,
            secao_selecao,
            secao_favoritas,
            secao_mais_sabores,
            secao_comunidade,
            secao_usuario,
        ])
        carregar_dados_usuario()

    mostrar_catalogo()
    return container_principal