# Escolher as ferramentas, camada a camada

Regras para a recomendação:
- Se a pessoa já usa uma ferramenta que faz o trabalho, fica com essa.
- «Quero o mais simples» → plataforma pronta. «Quero ter tudo meu e não pagar comissões» → stack própria.
- Menos ferramentas é melhor: cada ligação a mais é um sítio a mais para falhar.
- Preços, comissões e meios de pagamento mudam: confirma sempre no site de cada serviço, com a pessoa a ver, antes de decidir.

## As duas rotas

| | Plataforma pronta | Stack própria |
|---|---|---|
| Tempo até vender | 1 a 2 dias | 1 a 2 semanas |
| Custo | comissão por venda e/ou mensalidade | serviços quase grátis no início + taxas de pagamento |
| Precisa de código | não | sim (site Next.js ou parecido) |
| Controlo | o da plataforma | total |
| Bom para | primeiro produto, validar a oferta | escola com várias ofertas, marca forte, quem já vende |

## Camadas

### 1. Domínio
| Opção | Quando |
|---|---|
| Cloudflare | preço de custo, DNS rápido e email de reencaminhamento grátis. Recomendado na stack própria. |
| Onde já está (GoDaddy, Namecheap, Hostinger, PTisp, Amen…) | não mudes só por mudar: muda só os registos DNS lá. |
| Domínio da plataforma | dá para começar sem domínio (ex.: subdomínio da Hotmart ou da Kajabi); liga um domínio próprio depois. |

### 2. Pagamentos
| Opção | Quando |
|---|---|
| Hotmart | público em Portugal e no Brasil, quer afiliados, quer pagamento e área de alunos num só sítio. Cobra comissão por venda. |
| Stripe | stack própria ou plataformas como Kajabi/Teachable; cartões, Apple Pay, e na Europa MB WAY, Multibanco e Klarna conforme a conta. |
| Kiwify, Eduzz | sobretudo para o Brasil. |
| Easypay, Eupago, ifthenpay | MB WAY e Multibanco em Portugal, ligados por API ou por plugin; exigem mais montagem. |
| PayPal | como meio extra, não como único. |

Pergunta sempre: precisa de faturas certificadas em Portugal? Se sim, diz-lhe para confirmar com o contabilista como a plataforma emite ou se precisa de um programa de faturação (ex.: InvoiceXpress, Moloni) ligado às vendas.

### 3. Área de alunos (onde estão as aulas)
| Opção | Quando |
|---|---|
| A da plataforma (Hotmart Club, Kajabi, Teachable, Thinkific, LearnWorlds, Memberkit) | o mais simples. |
| Supabase + site próprio | stack própria (é a da Viral Club Academy). |
| Comunidade (Circle, Skool, grupo privado) | clube mensal e mentorias em grupo. |
| Notion ou Google Drive partilhado | só para um produto pequeno (ebook, templates). Não protege o acesso. |

Vídeos: na plataforma, ou Vimeo, Bunny Stream, Panda Video, ou Supabase Storage privado. Nunca vídeos públicos no YouTube para conteúdo pago (não listado ainda pode ser partilhado).

### 4. Emails de acesso (login, recibo, boas-vindas)
| Opção | Quando |
|---|---|
| Os da plataforma | vêm feitos; só traduzir e pôr o nome da escola. |
| Resend | stack própria, ligado ao Supabase por SMTP. |
| Brevo, Postmark, Amazon SES | alternativas ao Resend com SMTP. |

### 5. Email marketing (lista, sequências, lançamentos)
MailerLite, Brevo, Kit (ConvertKit), ActiveCampaign, ou o da plataforma (Kajabi tem). Recomendação para quem começa: o que tiver plano grátis suficiente e editor simples. Liga-se à venda por integração nativa, por webhook ou por Zapier/Make.

### 6. Página de vendas
A da plataforma, o site próprio (Vercel), ou um construtor (Framer, Webflow, Carrd, WordPress + Elementor, Hostinger). O texto vem da fase 3, a estrutura da página é a do Módulo 3 da plataforma.

### 7. Instagram e automações
Link na bio (link direto ou página de links: a própria do site, Linktree, Beacons), automação de DM por palavra-chave (ManyChat ou outra ferramenta aprovada pela Meta), pixel da Meta e Google Analytics. Ver `ligacoes.md`.

## Mostrar a decisão

No fim, mostra uma tabela «Camada · Ferramenta · Porquê · Custo a confirmar» e pede o «sim» antes de abrir o browser.
