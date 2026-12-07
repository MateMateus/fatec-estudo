# Estudo Fatec

Site pessoal de estudo por questões para o Vestibular Fatec (Vite + React + TypeScript + Tailwind, PWA).
O banco de questões e as imagens são arquivos estáticos em `public/` (gerados pelos scripts de `scripts/`).

## Rodar no computador

```bash
npm install
npm run dev        # http://localhost:5173
npm test           # testes do agendamento, dos blocos, do backup e do Markdown/KaTeX
npm run build      # gera dist/
```

## Publicar na Vercel (modo local, antes da Fase 4)

1. Suba o repositório para o GitHub.
2. Na Vercel: **Add New → Project**, escolha o repositório.
3. Em **Root Directory**, selecione `fatec-estudo` (o repositório tem outros projetos).
4. Framework: **Vite** (detectado). Build: `npm run build`; Output: `dist` (já estão no `vercel.json`).
5. Deploy. No celular, abra o endereço e use **Adicionar à tela inicial** para instalar.

Sem as variáveis do Supabase o app funciona em **modo local**: tudo fica no IndexedDB do aparelho.
Use **Config → Exportar backup** de vez em quando; o backup pode ser importado em outro aparelho
(as respostas são juntadas, nada é apagado).

## Conta e sincronização (celular + PC)

Siga o passo a passo em [SUPABASE.md](SUPABASE.md): criar o projeto, rodar `supabase/schema.sql`,
criar seu usuário, preencher `.env.local` (a partir de `.env.example`) e configurar as variáveis na Vercel.

## Como o estudo funciona

- Bloco de 10 questões: primeiro até 5 revisões vencidas; o resto são novas, priorizando disciplinas
  de peso maior e de pior acerto, no máximo 3 da mesma disciplina.
- Correção dos erros e chutes: dica 1 → nova tentativa → dica 2 → nova tentativa → resolução e
  “por que não é” → tipo de erro.
- Agenda: erro ou chute volta no mesmo dia (com pelo menos 1 bloco de intervalo), depois em 2 dias e
  em 5 dias; acerto avança uma etapa; questão nova acertada vai direto para 2 dias. Dominada = 2 acertos
  “tenho certeza” em dias diferentes. Errou de novo, o ciclo recomeça.
- O estado de cada questão é sempre recalculado a partir do registro de respostas (só inserção),
  em `src/lib/agenda.ts`.

## Provas novas

Rodar o pipeline de `extracao/STATUS.md`; a prova entra no `public/data/index.json` e aparece no site
sem mexer no progresso (o progresso é guardado pelo id da questão).
