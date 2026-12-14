# Variáveis de ambiente na Vercel

Tudo o que começa por `NEXT_PUBLIC_` fica visível no navegador: as secretas nunca levam esse prefixo. A chave do Resend para os emails de login não vai para a Vercel: vai para Supabase → SMTP Settings.

| Nome | Onde se tira | Exemplo | Secreta? |
|---|---|---|---|
| `NEXT_PUBLIC_SITE_URL` | o teu domínio | `https://nomedaescola.com` | Não |
| `NEXT_PUBLIC_SUPABASE_URL` | Supabase → Project Settings → API → Project URL | `https://abcd.supabase.co` | Não |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Supabase → API → anon / publishable | `eyJhbGci… ou sb_publishable_…` | Não (protegida pela RLS) |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase → API → service_role / secret | `eyJhbGci… ou sb_secret_…` | Sim, ignora a RLS |
| `STRIPE_SECRET_KEY` | Stripe → Developers → API keys → Secret key | `sk_test_… / sk_live_…` | Sim |
| `STRIPE_WEBHOOK_SECRET` | Stripe → Webhooks → o endpoint → Signing secret | `whsec_…` | Sim |
| `STRIPE_PRICE_ALLIN` | Stripe → produto → preço → ID | `price_…` | Não |
| `STRIPE_PRICE_MAQUINA` | um por cada curso à venda | `price_…` | Não |
| `RESEND_API_KEY` | Resend → API Keys (só se o site enviar emails próprios) | `re_…` | Sim |
