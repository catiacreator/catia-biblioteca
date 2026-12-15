# Rota plataforma pronta

O objetivo é o mesmo em qualquer plataforma. Os menus mudam: procura pelo texto no ecrã. Se a plataforma não estiver aqui, segue os passos gerais.

## Passos gerais (qualquer plataforma)

| # | Passo | Prova |
|---|---|---|
| 1 | A pessoa cria a conta e faz o login. Dados fiscais, IBAN e documento são dela. | painel aberto, conta verificada ou «pendente» anotado |
| 2 | Criar o produto com o nome, a descrição e a imagem aprovados na fase 3. | produto em rascunho |
| 3 | Preço, moeda (EUR), forma de pagamento (única, parcelada, mensal) e meios de pagamento. | preço visível no checkout de teste |
| 4 | Área de alunos: módulos e aulas pela estrutura aprovada. Vídeos carregados pela pessoa ou por ti se ela tiver os ficheiros. | aula 1 abre no modo de pré-visualização |
| 5 | Emails automáticos (acesso, recibo, boas-vindas): traduzir e pôr o nome da escola. Mostra o texto antes de guardar. | email de teste recebido |
| 6 | Checkout: logótipo, cores, campos pedidos (o mínimo), order bump se houver. | checkout com a marca |
| 7 | Página de vendas: da plataforma ou externa com o link do checkout no botão. | botão leva ao checkout |
| 8 | Domínio próprio (opcional): registos DNS copiados do ecrã da plataforma para o fornecedor do domínio. Confirmação antes de mexer no DNS. | domínio ativo com cadeado |
| 9 | Compra de teste (modo de teste, cupão de 100 % ou compra e reembolso). | acesso chega por email e a aula abre |
| 10 | Publicar o produto. Só com o «sim». | produto ativo |

## Hotmart (pistas)
- Produto: **Produtos → Criar produto**, tipo curso online / ebook / comunidade conforme a fase 3.
- Área de alunos: **Hotmart Club** (Área de Membros) com módulos e aulas.
- Checkout: personalização do checkout e ofertas (order bump, upsell) nas definições do produto.
- Integrações: procura **Ferramentas** → webhook / API e notificações, para avisar outras ferramentas de cada venda. O token é da pessoa: ela copia e cola.
- Afiliados: só se a pessoa quiser; regras de comissão confirmadas com ela.
- Confirma no ecrã os meios de pagamento disponíveis para Portugal e a comissão em vigor.

## Kajabi, Teachable, Thinkific, LearnWorlds (pistas)
- Pagamentos costumam ligar à Stripe e/ou PayPal: a pessoa faz o login na Stripe dentro do processo de ligação.
- Produto/curso → ofertas (preço) → checkout → página de vendas da plataforma.
- Domínio próprio nas definições do site, com os registos que o ecrã mostrar.

## Memberkit, Circle, Skool (pistas)
- Normalmente não vendem sozinhas: ligam-se a um checkout (Hotmart, Stripe, Kiwify) por integração nativa ou webhook. Confirma a integração antes de montar.
- Testa que a compra cria o acesso e que o reembolso o tira.

## Quando algo falha
1. Vê o histórico de notificações/webhooks da plataforma de pagamento: a venda foi enviada? que resposta teve?
2. Confirma que o email da compra é o mesmo da conta de aluno.
3. Procura na ajuda da plataforma pelo texto exato do erro. Não mexas em duas coisas ao mesmo tempo.
