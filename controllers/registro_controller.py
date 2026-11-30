import hashlib
from io import BytesIO
import os
import ssl
import urllib.request

from controllers.base import BaseController, traduzir_erro
from controllers.validacao import (
    limpar_texto,
    validar_inteiro_positivo,
    validar_texto,
    validar_url_opcional,
    validar_uuid,
)
from models.registro import RegistroModel

PASTA_ASSETS_PRATOS = os.path.join("assets", "pratos")


def salvar_link_como_jpg(url: str) -> str:
    """Baixa a imagem do link informado, salva em assets/pratos/*.jpg e retorna a rota local."""
    if not url or url.startswith("/pratos/"):
        return url

    os.makedirs(PASTA_ASSETS_PRATOS, exist_ok=True)
    hash_nome = hashlib.md5(url.encode("utf-8")).hexdigest()[:16]
    caminho_local = os.path.join(PASTA_ASSETS_PRATOS, f"{hash_nome}.jpg")
    rota_web = f"/pratos/{hash_nome}.jpg"

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
            ),
            "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=10, context=ctx) as resp:
            dados = resp.read()
    except Exception:
        raise ValueError("Não foi possível baixar a imagem deste link. Verifique se o endereço está acessível.")

    if not dados or len(dados) < 512:
        raise ValueError("O link informado não retornou uma imagem válida.")

    try:
        from PIL import Image

        img = Image.open(BytesIO(dados)).convert("RGB")
        img.save(caminho_local, format="JPEG", quality=88)
    except ImportError:
        with open(caminho_local, "wb") as f:
            f.write(dados)
    except Exception:
        raise ValueError("O arquivo do link não é uma imagem válida.")

    return rota_web


class RegistroController(BaseController):
    def __init__(self, sessao: dict):
        super().__init__(sessao)
        self.model = RegistroModel(sessao["client"])

    def listar(self) -> tuple[bool, list[dict] | str]:
        try:
            self.exigir_login()
            return True, self.model.listar()
        except Exception as e:
            return False, traduzir_erro(e)

    def _preparar_dados(
        self,
        categoria_id: str,
        titulo: str,
        descricao: str,
        tempo_preparo: str | int,
        rendimento: str,
        ingredientes: str,
        modo_preparo: str,
        dica_chef: str,
        imagem_url: str,
    ) -> dict:
        url_validada = validar_url_opcional(imagem_url)
        caminho_jpg = salvar_link_como_jpg(url_validada) if url_validada else ""

        return {
            "categoria_id": validar_uuid(categoria_id, "Categoria"),
            "titulo": validar_texto(titulo, "Nome da receita", minimo=2, maximo=100),
            "descricao": validar_texto(descricao, "Descrição curta", minimo=5, maximo=400),
            "tempo_preparo": validar_inteiro_positivo(tempo_preparo, "Tempo de preparo (min)", 1, 1440),
            "rendimento": validar_texto(rendimento, "Rendimento", minimo=1, maximo=50),
            "ingredientes": validar_texto(ingredientes, "Ingredientes", minimo=5, maximo=3000),
            "modo_preparo": validar_texto(modo_preparo, "Modo de preparo", minimo=5, maximo=5000),
            "dica_chef": limpar_texto(dica_chef)[:500],
            "imagem_url": caminho_jpg,
        }

    def criar(
        self,
        categoria_id: str,
        titulo: str,
        descricao: str,
        tempo_preparo: str | int,
        rendimento: str,
        ingredientes: str,
        modo_preparo: str,
        dica_chef: str = "",
        imagem_url: str = "",
    ) -> tuple[bool, str]:
        try:
            user_id = self.exigir_login()
            dados = self._preparar_dados(
                categoria_id, titulo, descricao, tempo_preparo,
                rendimento, ingredientes, modo_preparo, dica_chef, imagem_url
            )
            dados["user_id"] = user_id
            self.model.criar(dados)
            return True, "Receita adicionada ao seu caderno Sabor Terra!"
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, traduzir_erro(e)

    def atualizar(
        self,
        registro_id: str,
        categoria_id: str,
        titulo: str,
        descricao: str,
        tempo_preparo: str | int,
        rendimento: str,
        ingredientes: str,
        modo_preparo: str,
        dica_chef: str = "",
        imagem_url: str = "",
    ) -> tuple[bool, str]:
        try:
            self.exigir_login()
            rid = validar_uuid(registro_id, "Receita")
            dados = self._preparar_dados(
                categoria_id, titulo, descricao, tempo_preparo,
                rendimento, ingredientes, modo_preparo, dica_chef, imagem_url
            )
            self.model.atualizar(rid, dados)
            return True, "Receita atualizada com sucesso!"
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, traduzir_erro(e)

    def excluir(self, registro_id: str) -> tuple[bool, str]:
        try:
            self.exigir_login()
            rid = validar_uuid(registro_id, "Receita")
            self.model.excluir(rid)
            return True, "Receita excluída."
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, traduzir_erro(e)