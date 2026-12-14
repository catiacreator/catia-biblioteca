# Erros comuns

Começa sempre por ver a resposta do webhook em Stripe → Developers → Webhooks.

## Pagou e não recebeu acesso

Abre o webhook na Stripe e vê a resposta. 400 = whsec errado ou de outro modo (teste vs real). 500 = erro ao gravar no Supabase (nome de coluna, chave secreta em falta). Corrige e carrega em «Resend».

## O link do email abre o localhost

Em Supabase → URL Configuration, o Site URL ainda é localhost. Muda para o domínio e acrescenta-o às Redirect URLs.

## «Email rate limit exceeded»

Estás a usar o envio de origem do Supabase. Liga o Resend em Authentication → Emails → SMTP Settings e sobe o limite em Authentication → Rate Limits.

## Domínio com «Too many redirects»

A nuvem do Cloudflare está laranja nos registos da Vercel. Põe em DNS only (cinzenta).

## Mudei uma chave e nada mudou

As variáveis só entram numa publicação nova: Vercel → Deployments → Redeploy.

## A aluna vê cursos que não comprou

A RLS está desligada ou a página verifica a compra só no navegador. Liga a RLS e faz a verificação no servidor.

## Compras em duplicado

Falta o unique em stripe_session_id ou usas insert em vez de upsert. A Stripe pode repetir o mesmo aviso.

## Multibanco pago e sem acesso

Falta o evento checkout.session.async_payment_succeeded no webhook.

## Emails de login no spam

O domínio não está verificado no Resend ou falta o DKIM ou o DMARC. Confirma «Verified» em Resend → Domains e envia do mesmo domínio.

## «Error sending magic link email»

Dados de SMTP errados no Supabase: o utilizador é resend, a palavra-passe é a chave re_… e o remetente tem de ser do domínio verificado. Vê o motivo em Resend → Logs.

## Comprou com outro email

O acesso segue o email do checkout. Corrige o email na linha da tabela compras e reenvia o convite em Authentication → Users.

