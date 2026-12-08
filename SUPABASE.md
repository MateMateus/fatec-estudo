# Passo a passo: conta e sincronização (Supabase + Vercel)

**Isto é opcional.** O site abre direto, sem login, e salva tudo no aparelho. Só faça este passo a passo
se quiser o mesmo progresso no celular e no PC. Depois de configurar, entre uma vez em **Config →
Sincronizar celular e PC** em cada aparelho. A sessão fica guardada, então não pede login de novo.

Tempo estimado: 20 minutos. Tudo no plano gratuito.
Enquanto você não fizer isto, o app funciona em **modo local** (só no aparelho). Seu progresso do modo
local **não se perde**: no primeiro login ele sobe sozinho para a conta.

> Os nomes dos menus do Supabase mudam de vez em quando. Se algum não bater exatamente, procure o nome
> parecido na mesma área.

---

## 1. Criar o projeto no Supabase

1. Entre em <https://supabase.com> e crie uma conta (pode ser com o GitHub).
2. **New project**:
   - Name: `estudo-fatec` (qualquer nome).
   - Database Password: gere uma senha forte e guarde (não vai no app).
   - Region: **South America (São Paulo)**.
3. Espere o projeto terminar de criar (1–2 minutos).

## 2. Criar as tabelas e as regras de segurança

1. No menu lateral, abra **SQL Editor** → **New query**.
2. Abra o arquivo [`supabase/schema.sql`](supabase/schema.sql) deste projeto, copie **tudo** e cole no editor.
3. Clique em **Run**. Deve aparecer "Success. No rows returned".
4. Confira em **Table Editor**: devem existir as tabelas `respostas`, `config`, `redacoes` e `reportes`,
   todas com o selo **RLS enabled**.

O que esse SQL garante:
- RLS ligado em todas as tabelas: cada linha só pode ser lida e gravada por quem é dono dela
  (`user_id = auth.uid()`). Sem login, nada é lido nem gravado.
- `respostas` é só de inserção: não aceita alteração nem exclusão.
- Configuração, redações e reportes: o servidor sempre mantém a versão mais recente (`updated_at`),
  mesmo que os aparelhos enviem fora de ordem.

## 3. Desligar o cadastro público

1. **Authentication** → **Sign In / Providers** (em alguns painéis: **Authentication → Settings**).
2. Desligue **Allow new users to sign up** e salve.
3. Deixe o provedor **Email** ligado (é o login por e-mail e senha). Não precisa configurar link mágico.

## 4. Criar o seu usuário

1. **Authentication** → **Users** → **Add user** → **Create new user**.
2. Preencha seu e-mail e uma senha.
3. Marque **Auto Confirm User** (assim não precisa confirmar por e-mail).
4. **Create user**.

## 5. Copiar o endereço e a chave PÚBLICA

1. Clique em **Connect** no topo do projeto, ou vá em **Project Settings → API Keys / Data API**.
2. Copie:
   - **Project URL** (algo como `https://abcdxyz.supabase.co`);
   - a chave **pública**: `anon` `public` (começa com `eyJ…`) **ou** `publishable` (começa com `sb_publishable_…`).
3. **Nunca** use a `service_role` / `secret`. Ela ignora as regras de segurança. O app se recusa a usar
   essa chave e mostra um aviso vermelho se ela for colocada por engano.

## 6. Testar no seu computador (opcional)

Na pasta `fatec-estudo`:

```bash
cp .env.example .env.local
```

Edite `.env.local` e cole a URL e a chave pública. Depois:

```bash
npm run dev
```

Abra o endereço que aparecer, entre em **Config → Sincronizar celular e PC** e veja o selo no topo virar **sincronizado**.
O `.env.local` está no `.gitignore`: ele **não** vai para o GitHub.

## 7. Publicar na Vercel com as variáveis

1. Na Vercel, abra o projeto (ou crie: **Add New → Project**, escolha o repositório e em
   **Root Directory** selecione `fatec-estudo`).
2. **Settings → Environment Variables**, adicione as duas, marcando **Production** e **Preview**:
   - `VITE_SUPABASE_URL` = Project URL
   - `VITE_SUPABASE_ANON_KEY` = chave pública
   - **Opcional, para não ter login em nenhum aparelho:** adicione também
     `VITE_SYNC_EMAIL` = o e-mail do usuário do passo 4 e `VITE_SYNC_SENHA` = a senha dele.
     O site entra sozinho na primeira vez que abrir com internet. Atenção: essas duas ficam dentro do
     código do site publicado, e quem abrir o código consegue ler. Use uma senha que você não usa em
     nenhum outro lugar.
3. **Deployments** → nos três pontinhos do último deploy → **Redeploy** (as variáveis só valem em um
   build novo).
4. Abra o site no PC e no celular e, em **Config → Sincronizar celular e PC**, entre com o usuário do passo 4. No celular, use
   **Adicionar à tela inicial** para instalar.

## 8. Como a sincronização funciona no dia a dia

- Tudo grava primeiro no aparelho e entra numa fila. Funciona sem internet.
- A fila sobe sozinha quando há internet. O app também baixa o que veio do outro aparelho ao abrir e
  ao voltar para a aba.
- Selo no topo (toque nele para sincronizar na hora):
  - **sincronizado**: tudo enviado e recebido;
  - **pendente (n)**: n alterações esperando envio;
  - **offline**: sem internet, as alterações ficam guardadas e sobem depois;
  - **erro (n)**: o servidor recusou ou falhou. A mensagem aparece em **Config → Conta**.
- O **bloco em andamento** fica só no aparelho onde você começou. O que sincroniza são as respostas.
- O estado de cada questão (nova, em revisão, dominada, próxima revisão) é recalculado a partir das
  respostas. Por isso juntar celular e PC nunca dá conflito.
- **Config → Exportar backup** continua disponível. Faça um de vez em quando.

## 9. Observações do plano gratuito

- Projetos gratuitos do Supabase são pausados depois de um tempo sem uso (cerca de uma semana).
  Se o selo ficar em **erro** depois de dias parado, entre no painel do Supabase e clique em
  **Restore / Resume project**. Nada se perde: o app continua salvando no aparelho e sobe tudo quando
  o projeto voltar.
- O volume de dados deste app (algumas dezenas de milhares de respostas) fica muito abaixo dos
  limites gratuitos.

## Resumo de segurança

- RLS ligado em todas as tabelas, com `user_id = auth.uid()`.
- No navegador só existe a chave pública, vinda de variável de ambiente.
- A `service_role` nunca é usada, e o app recusa essa chave.
- Nenhuma chave no repositório: `.env.local` é ignorado pelo Git, e o `.env.example` só tem textos de exemplo.
- Cadastro público desligado. O único usuário é o que você criou no painel.
