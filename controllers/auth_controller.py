from controllers.limitador import LIMITADOR_GLOBAL
from controllers.validacao import validar_email, validar_texto
from models.database import criar_cliente_supabase


class AuthController:
    def __init__(self, sessao: dict, cfg):
        self.sessao = sessao
        self.cfg = cfg

    def login(self, email_raw: str, senha: str) -> tuple[bool, str]:
        try:
            email = validar_email(email_raw)
        except ValueError as e:
            return False, str(e)

        if not senha or len(senha) < 8:
            return False, "E-mail ou senha inválidos."

        chave_sessao = f"sessao:{id(self.sessao)}"
        chave_email = f"email:{email}"

        try:
            LIMITADOR_GLOBAL.verificar(chave_sessao)
            LIMITADOR_GLOBAL.verificar(chave_email)
        except ValueError as e:
            return False, str(e)

        try:
            client = self.sessao["client"]
            resp = client.auth.sign_in_with_password({"email": email, "password": senha})
            if not resp.user:
                LIMITADOR_GLOBAL.registrar_falha(chave_sessao)
                LIMITADOR_GLOBAL.registrar_falha(chave_email)
                return False, "E-mail ou senha inválidos."

            LIMITADOR_GLOBAL.limpar(chave_sessao)
            LIMITADOR_GLOBAL.limpar(chave_email)
            self.sessao["logado"] = True
            self.sessao["user_id"] = resp.user.id
            self.sessao["email"] = resp.user.email
            return True, "Bem-vindo ao Sabor Terra!"
        except Exception as exc:
            print("ERRO LOGIN SUPABASE:", repr(exc))
            LIMITADOR_GLOBAL.registrar_falha(chave_sessao)
            LIMITADOR_GLOBAL.registrar_falha(chave_email)
            msg_erro = str(exc)
            if "Invalid API key" in msg_erro:
                return False, "Chave SUPABASE_KEY inválida no arquivo .env."
            if "Email not confirmed" in msg_erro:
                return False, "E-mail ainda não confirmado no Supabase."
            return False, "E-mail ou senha inválidos."

    def cadastrar(self, nome_raw: str, email_raw: str, senha: str) -> tuple[bool, str]:
        try:
            nome = validar_texto(nome_raw, "Nome", minimo=2, maximo=80)
            email = validar_email(email_raw)
        except ValueError as e:
            return False, str(e)

        if not senha or len(senha) < 8 or len(senha) > 128:
            return False, "A senha deve ter entre 8 e 128 caracteres."

        try:
            client = self.sessao["client"]
            resp = client.auth.sign_up({
                "email": email,
                "password": senha,
                "options": {"data": {"nome": nome}},
            })
            if not resp.user:
                return False, "Não foi possível concluir o cadastro. Verifique os dados."

            # Garante o registro do perfil na tabela 'perfis' se a sessão já estiver ativa
            try:
                if resp.session:
                    client.table("perfis").upsert({
                        "id": resp.user.id,
                        "nome": nome,
                        "email": email,
                    }).execute()
            except Exception as exc_perfil:
                print("AVISO PERFIL:", repr(exc_perfil))

            self.sessao["logado"] = True
            self.sessao["user_id"] = resp.user.id
            self.sessao["email"] = resp.user.email
            return True, "Conta criada com sucesso! Aproveite nossas receitas."
        except Exception as exc:
            print("ERRO CADASTRO SUPABASE:", repr(exc))
            msg_erro = str(exc)
            if "User already registered" in msg_erro:
                return False, "Este e-mail já está cadastrado. Clique em 'Faça login'."
            if "Invalid API key" in msg_erro:
                return False, "Chave SUPABASE_KEY inválida no arquivo .env."
            if "Database error" in msg_erro:
                return False, "Erro interno no banco do Supabase ao salvar usuário."
            return False, f"Erro no cadastro: {msg_erro}"

    def logout(self) -> None:
        try:
            self.sessao["client"].auth.sign_out()
        except Exception:
            pass
        self.sessao["client"] = criar_cliente_supabase(self.cfg)
        self.sessao["logado"] = False
        self.sessao["user_id"] = None
        self.sessao["email"] = None