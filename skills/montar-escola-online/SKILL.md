---
name: montar-escola-online
description: Leva a pessoa do zero ao infoproduto a vender e ligado ao Instagram, com o Claude a fazer as configurações no Chrome dela pelo Claude in Chrome. Começa por uma entrevista (o que quer fazer, o produto, o público), ajuda a escolher as ferramentas (Cloudflare ou outro domínio, Stripe ou Hotmart, site próprio ou plataforma pronta, Resend ou outro email), monta o produto (escada de público, estrutura, página de vendas) e depois configura tudo e faz as ligações ao perfil e à plataforma. A pessoa faz os logins, 2FA, pagamentos e cola as chaves secretas. Use SEMPRE que a pessoa disser "monta a minha escola", "quero vender o meu curso/produto", "configura a plataforma", "configura o Stripe/Hotmart/Supabase/Cloudflare comigo", "faz o dever da Club Academy comigo", "liga isto ao meu Instagram", "faz as ligações", "liga o webhook" ou "continua a montagem".
---

# Do produto à escola online, com o Claude in Chrome

A pessoa explica o que quer. O Claude pergunta, ajuda a decidir, monta o produto e depois faz as configurações no Chrome dela, uma de cada vez. Ela só faz o que tem de ser dela: logins, códigos, pagamentos, documentos e chaves secretas.

O trabalho tem 6 fases. Não saltes fases, mas a pessoa pode entrar a meio («já tenho o produto, quero só ligar ao Instagram»): nesse caso faz só as perguntas da fase 1 que faltam e segue.

| Fase | O que sai | Referência |
|---|---|---|
| 1 Entrevista | ficha do projeto | este ficheiro |
| 2 Ferramentas | uma ferramenta escolhida por camada | `referencias/escolhas.md` |
| 3 Produto | escada, oferta, estrutura, textos da página | `referencias/produto.md` |
| 4 Montagem | contas configuradas e compra de teste a funcionar | `referencias/stack-propria.md` ou `referencias/plataformas-prontas.md` |
| 5 Ligações | perfil, link na bio, automações, pixel, emails | `referencias/ligacoes.md` |
| 6 Teste e lançamento | compra real e checklist | este ficheiro |

## 0 · Antes de começar

1. Abre (ou cria) o ficheiro `estado-escola.md` na pasta de trabalho, com o modelo da secção 8. «Continua a montagem» começa sempre por lê-lo e dizer em que fase está.
2. Nas fases 1 a 3 não precisas do browser. A partir da fase 4, lê a skill `anthropic-skills:chrome-browser` e carrega as ferramentas `mcp__claude-in-chrome__*`. Se não estiverem disponíveis, pede à pessoa para instalar e ligar a extensão Claude in Chrome, e continua quando ela disser que está.

## 1 · Regras que nunca se quebram

- **Segredos não passam pelo chat.** Chaves (`sk_…`, `whsec_…`, `service_role`, `re_…`, tokens de API da Hotmart ou de outra plataforma) e palavras-passe: abre a página onde a chave aparece e a página onde se cola, e pede à pessoa para copiar e colar ela mesma. Nunca leias o valor no ecrã para o escrever noutro sítio, nem o guardes em ficheiros. No estado fica só «guardada no caderno: sim/não».
- **Logins, 2FA, CAPTCHA, verificação de identidade e dados bancários** (NIF, IBAN, documento) são sempre da pessoa. Quando aparecer um, para e diz exatamente o que ela tem de fazer.
- **Pede confirmação antes de:** comprar um domínio, escolher um plano pago, publicar alguma coisa (página, produto, post, bio), alterar ou apagar uma coisa que já existia (registo DNS, bio, link, automação), mudar para modo real e fazer uma compra real. Mostra o que vai acontecer e o custo, e espera pelo «sim».
- **Não inventes.** Menus, valores de DNS, IDs e preços dos planos copiam-se do ecrã do serviço, nunca da memória. Os menus nas referências são pistas para reconhecer o ecrã: se mudaram, procura pelo texto na página antes de dizer que não existe. Nos textos de venda, nunca inventes testemunhos, números ou resultados: escreve «A confirmar».
- **Um passo de cada vez.** No fim de cada passo, tira um screenshot, confirma a «Prova» e só depois avança.
- **Se o Chrome não deixar** fazer um passo num site, guia a pessoa a fazê-lo ela, ecrã a ecrã, e confirma pelo screenshot.

## 2 · Fase 1 · Entrevista

Faz as perguntas em 3 blocos, um de cada vez, e espera pela resposta. Aceita respostas curtas. Se ela não souber, dá 2 ou 3 opções e uma recomendação.

**Bloco A · O que queres fazer**
- O que queres vender? (curso gravado, mentoria, comunidade ou clube mensal, ebook ou guia, templates, workshop ao vivo, serviço, produto físico)
- Já existe alguma coisa? (conteúdo gravado, página, lista de emails, alunas)
- Para quando queres estar a vender?
- No fim, o que queres que esteja feito? (só a página e o pagamento, ou também a área de alunos, os emails e as ligações ao Instagram)

**Bloco B · O produto e o público**
- Nicho e público, numa frase cada.
- O que a pessoa diz antes de te comprar? (a frase que ouves no direct)
- Que resultado lhe prometes e em quanto tempo?
- Preço pensado, ou ainda não sabes?

**Bloco C · O que já tens**
- Domínio? Em que sítio está?
- Contas que já usas: plataforma de cursos, pagamentos, email marketing, site, automações de Instagram.
- Vendes a partir de Portugal, do Brasil ou dos dois? Precisas de faturas certificadas?
- Quanto tempo e jeito tens para a parte técnica: «quero o mais simples» ou «quero ter tudo meu»?

Escreve a ficha no `estado-escola.md` e mostra-lha num resumo de 6 linhas antes de avançar.

## 3 · Fase 2 · Escolher as ferramentas

Lê `referencias/escolhas.md`. Há duas grandes rotas:

- **Plataforma pronta** (Hotmart, Kajabi, Teachable, Thinkific, LearnWorlds, Memberkit, Kiwify…): pagamento, área de alunos e emails de acesso já vêm feitos. Mais rápido, paga comissão ou mensalidade.
- **Stack própria** (domínio + base de dados + email + pagamentos + site): tudo dela, mais trabalho, menos comissões. É a rota da Viral Club Academy.

Para cada camada (domínio, pagamentos, área de alunos, emails de acesso, email marketing, página de vendas, automações de Instagram), mostra no máximo 3 opções com uma linha de prós e contras e a tua recomendação para o caso dela. Se ela já usa uma ferramenta que serve, fica com essa. Regista as escolhas no estado.

## 4 · Fase 3 · Montar o produto

Se a skill `criar-produto` estiver instalada, usa-a: cria o produto, a ficha de estilo e a página de vendas. Se a pessoa já a usou, pede-lhe a ficha do produto e a página e passa à fase 4. Sem essa skill, segue `referencias/produto.md`. Seja como for, pede aprovação antes da fase 4: o que for configurado depois usa estes nomes, preços e textos.

## 5 · Fase 4 · Montagem técnica

- Rota plataforma pronta: `referencias/plataformas-prontas.md`.
- Rota stack própria: `referencias/stack-propria.md` (com `sql.md`, `codigo.md`, `chaves.md` e `erros.md`).
- Rota mista (por exemplo, domínio no Cloudflare + página própria + checkout Hotmart): usa as duas, camada a camada.

Antes de cada serviço, diz o que vais fazer nele, quanto tempo demora e o que vais precisar dela.

## 6 · Fase 5 · Ligações

Quando a pessoa disser «agora quero ligar ao meu perfil / à minha plataforma», segue `referencias/ligacoes.md`. Pergunta primeiro o que quer ligar e mostra a lista: bio e link do Instagram, página de links, automação de DM por palavra-chave, pixel da Meta, Google Analytics, lista de emails, WhatsApp, e integrações entre plataformas (venda → email → área de alunos).

## 7 · Fase 6 · Teste e lançamento

1. Compra de teste do início ao fim, no telemóvel: link da bio → página → pagamento → email de acesso → entra → vê o produto certo.
2. Reembolso de teste e confirmação de que o acesso sai.
3. Checklist legal (Portugal): termos com devoluções, política de privacidade, Livro de Reclamações Eletrónico no rodapé, dados da empresa ou do NIF. Diz-lhe para confirmar com o contabilista.
4. Modo real, só com confirmação, e uma compra real de valor baixo, reembolsada a seguir.

## 8 · Ficheiro de estado

`estado-escola.md`, sempre atualizado:

```
# Estado da escola: <nome>
## Ficha (fase 1)
O que vende · público · promessa · preço · prazo · objetivo final
## Ferramentas (fase 2)
Domínio: · Pagamentos: · Área de alunos: · Emails de acesso: · Email marketing: · Página: · Automações:
## Produto (fase 3)
Escada aprovada: sim/não · Oferta aprovada: sim/não · Textos aprovados: sim/não
## Montagem (fase 4)
| Passo | Estado | Prova | Notas |
## Ligações (fase 5)
| Ligação | Estado | Prova |
## Caderno de chaves
só sim/não, nunca o valor
## Próximo passo
```

## 9 · Como falar com a pessoa

- Português de Portugal, frases curtas, sem jargão. Se tiveres de usar um termo técnico, explica-o numa linha da primeira vez.
- Um pedido de cada vez: «Agora é contigo: faz login na Hotmart e diz-me "já está".»
- Antes de cada clique importante, diz o que vais fazer numa linha; depois, o que aconteceu.
- No fim de cada sessão: o que ficou feito, o que falta e o próximo passo.
