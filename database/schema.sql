-- 1. Remove tabelas antigas incompatíveis
DROP TABLE IF EXISTS receitas CASCADE;
DROP TABLE IF EXISTS categorias CASCADE;
DROP TABLE IF EXISTS perfis CASCADE;

-- 2. Cria a tabela de perfis
CREATE TABLE perfis (
    id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    nome TEXT NOT NULL,
    email TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Cria a tabela de categorias gastronômicas
CREATE TABLE categorias (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    nome TEXT NOT NULL,
    descricao TEXT DEFAULT '',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 4. Cria a tabela de receitas
CREATE TABLE receitas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    categoria_id UUID NOT NULL REFERENCES categorias(id) ON DELETE CASCADE,
    titulo TEXT NOT NULL,
    descricao TEXT NOT NULL,
    tempo_preparo INTEGER DEFAULT 30,
    rendimento TEXT DEFAULT '4 porções',
    imagem_url TEXT DEFAULT '',
    ingredientes TEXT NOT NULL,
    modo_preparo TEXT NOT NULL,
    dica_chef TEXT DEFAULT '',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 5. Ativa a segurança por linha (RLS)
ALTER TABLE perfis ENABLE ROW LEVEL SECURITY;
ALTER TABLE categorias ENABLE ROW LEVEL SECURITY;
ALTER TABLE receitas ENABLE ROW LEVEL SECURITY;

-- 6. Regras de acesso para perfis
CREATE POLICY "Usuarios gerenciam proprio perfil"
ON perfis FOR ALL
USING (auth.uid() = id)
WITH CHECK (auth.uid() = id);

-- 7. Regras de acesso para categorias
CREATE POLICY "Usuarios gerenciam proprias categorias"
ON categorias FOR ALL
USING (auth.uid() = user_id)
WITH CHECK (auth.uid() = user_id);

-- 8. Regras de acesso para receitas
CREATE POLICY "Usuarios gerenciam proprias receitas"
ON receitas FOR ALL
USING (auth.uid() = user_id)
WITH CHECK (auth.uid() = user_id);