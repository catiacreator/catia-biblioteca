# Stack própria: Cloudflare, Supabase, Resend, Stripe, GitHub e Vercel

Usa este ficheiro quando a pessoa escolheu ter o site e a área de alunos dela (código próprio). É o caminho da Viral Club Academy. Leva mais tempo a montar, mas não paga comissão por venda a uma plataforma e fica tudo com o nome dela.

Pré-requisito: o código do site já existe num repositório GitHub. Esta skill configura serviços, não escreve o site. Se não existir, a base está em `codigo.md`, num projeto Next.js.

Se a pessoa trocou uma peça (outro registador de domínio, outro serviço de email), segue o mesmo passo com a ferramenta dela: o objetivo de cada passo e a «Prova» continuam iguais. Vê `escolhas.md`.

### 2 · Cloudflare (20 min)

Abrir: `https://dash.cloudflare.com`

1. Domínio novo: **Domain Registration → Register Domains**, procura o nome. Mostra o preço e pede confirmação. A aluna paga.
   Domínio existente: **Add a domain**, escreve o domínio, plano Free. Mostra os dois nameservers e diz-lhe para os trocar no fornecedor antigo (pode demorar até 24 h). Guarda no estado «nameservers pendentes».
2. **Email → Email Routing → Enable**. Cria `ola@dominio` → Gmail dela. Diz-lhe para abrir o Gmail e carregar no link de verificação.
3. Não cries ainda os registos A/CNAME do site: ficam para o passo 6.

Prova: o domínio aparece como «Active» e o Email Routing como «Enabled».

### 3 · Supabase (40 min)

Abrir: `https://supabase.com/dashboard/new`

1. Novo projeto: nome da escola, região Europa (Frankfurt). Pede à aluna que gere e guarde ela a palavra-passe da base de dados.
2. **SQL Editor → New query**: cola o conteúdo de `referencias/sql.md` e carrega em **Run**. Confirma «Success. No rows returned».
3. **Authentication → Sign In / Providers → Email**: ligado.
4. **Authentication → URL Configuration**: Site URL `https://dominio`; Redirect URLs `https://dominio/**`, `https://*-<projeto>.vercel.app/**`, `http://localhost:3000/**`.
5. **Authentication → Emails → Templates**: traduz «Magic Link» e «Invite user» para português com o nome da escola (escreve o texto, mostra-o à aluna antes de guardar).
6. **Storage → New bucket** `videos`, privado.
7. **Project Settings → API**: mostra à aluna onde estão o Project URL, a chave `anon`/publishable e a `service_role`/secret. Ela copia as três para o caderno.

Prova: tabelas `compras` e `progresso` no Table Editor com o cadeado RLS ativo; bucket `videos` privado.

### 4 · Resend (20 min)

Abrir: `https://resend.com/domains`

1. **Add Domain**: o domínio da escola, região `eu-west-1` (Irlanda).
2. Se aparecer «Sign in to Cloudflare» / adição automática, usa-a. Se não, abre o DNS do Cloudflare noutro separador e cria cada registo copiando os valores do ecrã do Resend (MX `send`, TXT `send`, TXT `resend._domainkey`, TXT `_dmarc` com `v=DMARC1; p=none;`).
   - Nunca cries um segundo SPF na raiz do domínio. Se já houver um, mostra-o e pergunta.
3. **Verify DNS Records**. Se não verificar logo, regista «Resend a verificar» no estado e continua com a Stripe; volta aqui depois.
4. **API Keys → Create API Key**, Sending access, só este domínio. A aluna copia o `re_…` para o caderno (só aparece uma vez).
5. Supabase → **Authentication → Emails → SMTP Settings → Enable custom SMTP**: preenche Sender email `ola@dominio`, Sender name, Host `smtp.resend.com`, Port `465`, Username `resend`. O campo Password é a aluna que cola.
6. **Authentication → Rate Limits**: sobe os emails por hora para 100.
7. Teste: a aluna pede um link mágico para o email dela; confirma em Resend → Emails que ficou «Delivered».

Prova: domínio «Verified» no Resend e email de teste «Delivered».

### 5 · Stripe (30 min)

Abrir: `https://dashboard.stripe.com/test/products`

1. Confirma que o interruptor **Test mode** está ligado. Fica ligado até ao passo 8.
2. **Product catalog → Add product**, um por curso (nome, descrição, preço em EUR, One-off ou Recurring). Copia cada `price_…` para o estado (os IDs de preço não são secretos).
3. **Settings → Payment methods**: liga Cartões, MB WAY, Multibanco e Klarna (o que estiver disponível na conta).
4. **Settings → Branding**: logótipo e cores da escola. **Customer emails**: recibos ligados.
5. A ativação da conta (NIF, morada, IBAN, documento) é da aluna; pode ficar para depois do teste.
6. **Developers → API keys**: a aluna copia a `sk_test_…` para o caderno.

Prova: lista de produtos com preço; meios de pagamento ligados.

### 6 · GitHub e Vercel (30 min)

1. Se o site ainda não existir, para aqui e diz-lho: esta skill configura serviços, não escreve o site. Ela pode usar o código de `referencias/codigo.md` como base num projeto Next.js.
2. `https://vercel.com/new` → Import do repositório.
3. **Settings → Environment Variables** (Production e Preview): cria os nomes da tabela em `referencias/chaves.md`. Os valores não secretos (URL do site, URL do Supabase, chave anon, `price_…`) o Claude escreve; os secretos a aluna cola.
4. **Settings → Domains → Add**: domínio e `www`. Copia do ecrã da Vercel o registo A e o CNAME e cria-os no DNS do Cloudflare com o proxy **DNS only** (nuvem cinzenta). Escolhe o domínio principal e redireciona o outro.
5. **Deployments → ⋯ → Redeploy**.

Prova: «Valid Configuration» nos dois domínios e o site abre com cadeado.

### 7 · Webhook

Abrir: `https://dashboard.stripe.com/test/webhooks/create`

1. URL `https://dominio/api/stripe/webhook`.
2. Eventos: `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `charge.refunded` (+ `customer.subscription.deleted` se houver clube mensal).
3. A aluna revela o **Signing secret** e cola-o na Vercel como `STRIPE_WEBHOOK_SECRET`. Redeploy.

Prova: endpoint «Enabled» na Stripe.

### 8 · Compra de teste e modo real

1. A aluna abre o site, clica em «Comprar» e paga com `4242 4242 4242 4242`, data futura, qualquer CVC.
2. Verifica por esta ordem e mostra screenshot de cada um: webhook com resposta **200** → linha em Supabase **Table Editor → compras** → email de convite no Gmail → ao entrar vê o curso comprado e não os outros.
3. Reembolso de teste no painel da Stripe → estado `reembolsado` → o curso desaparece.
4. Se algo falhar, usa `referencias/erros.md` antes de mexer noutra coisa.
5. Modo real, só com confirmação: desliga o Test mode, recria produtos (novos `price_…`) e o webhook (novo `whsec_…`), a aluna cola `sk_live_…` e `whsec_…` na Vercel (Production), Redeploy, e uma compra real de valor baixo com cupão de 100 % ou reembolsada a seguir.

