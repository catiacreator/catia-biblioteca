# Código de base (Next.js)

## app/api/checkout/route.ts

```ts
import Stripe from "stripe";
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);
const site = process.env.NEXT_PUBLIC_SITE_URL!;

const PRECOS: Record<string, string | undefined> = {
  "all-in": process.env.STRIPE_PRICE_ALLIN,
  "maquina-de-conteudo": process.env.STRIPE_PRICE_MAQUINA,
};

export async function POST(req: Request) {
  const { produto } = await req.json();
  const price = PRECOS[produto];
  if (!price) return Response.json({ erro: "Produto desconhecido" }, { status: 400 });

  const sessao = await stripe.checkout.sessions.create({
    mode: "payment",                       // "subscription" para clube mensal
    line_items: [{ price, quantity: 1 }],
    allow_promotion_codes: true,
    metadata: { produto },
    success_url: `${site}/obrigada?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${site}/#planos`,
  });
  return Response.json({ url: sessao.url });
}
```

## app/api/stripe/webhook/route.ts

```ts
import Stripe from "stripe";
import { createClient } from "@supabase/supabase-js";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);
const admin = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.SUPABASE_SERVICE_ROLE_KEY!   // só aqui, no servidor
);
const site = process.env.NEXT_PUBLIC_SITE_URL!;

export async function POST(req: Request) {
  const corpo = await req.text();          // texto cru: a assinatura depende dele
  const assinatura = req.headers.get("stripe-signature") ?? "";
  let evento: Stripe.Event;
  try {
    evento = stripe.webhooks.constructEvent(corpo, assinatura, process.env.STRIPE_WEBHOOK_SECRET!);
  } catch {
    return new Response("Assinatura inválida", { status: 400 });
  }

  if (evento.type === "checkout.session.completed" ||
      evento.type === "checkout.session.async_payment_succeeded") {
    const s = evento.data.object as Stripe.Checkout.Session;
    if (s.payment_status !== "paid") return new Response("à espera do pagamento");
    const email = (s.customer_details?.email ?? "").toLowerCase();

    // upsert: se a Stripe repetir o aviso, não duplica
    const { error } = await admin.from("compras").upsert({
      email,
      produto: s.metadata?.produto ?? "desconhecido",
      stripe_session_id: s.id,
      stripe_payment_intent: String(s.payment_intent ?? ""),
      valor_cent: s.amount_total,
      estado: "pago",
    }, { onConflict: "stripe_session_id" });
    if (error) return new Response(error.message, { status: 500 }); // a Stripe tenta de novo

    // cria a conta e envia o convite; se já existir, dá erro e seguimos
    await admin.auth.admin.inviteUserByEmail(email, { redirectTo: `${site}/entrar` }).catch(() => {});
  }

  if (evento.type === "charge.refunded") {
    const c = evento.data.object as Stripe.Charge;
    await admin.from("compras").update({ estado: "reembolsado" })
      .eq("stripe_payment_intent", String(c.payment_intent));
  }

  return new Response("ok");
}
```

## Email de boas-vindas pelo Resend (opcional, dentro do webhook)

```ts
// dentro do webhook, depois do upsert da compra
await fetch("https://api.resend.com/emails", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    from: "Nome da Escola <ola@nomedaescola.com>",
    to: [email],
    subject: "Bem-vinda à academia",
    html: `<p>Obrigada pela tua compra!</p>
           <p>Entra em <a href="${site}/entrar">${site}/entrar</a> com este email.</p>`,
  }),
});
```

## Verificação de acesso em cada página de curso (servidor)

```ts
const { data: { user } } = await supabase.auth.getUser();
if (!user) redirect("/entrar");

// a RLS já filtra pelas compras do email desta aluna
const { data: compras } = await supabase
  .from("compras").select("produto").eq("estado", "pago");
const temAcesso = compras?.some(c => c.produto === "all-in" || c.produto === CURSO);
if (!temAcesso) redirect("/#planos");

// bucket privado: link temporário de 2 horas
const { data } = await supabase.storage.from("videos")
  .createSignedUrl(`${CURSO}/aula-01.mp4`, 7200);
```

Página `/entrar`: `supabase.auth.signInWithOtp({ email, options: { emailRedirectTo: site + "/auth/callback" } })`.
`/auth/callback`: `exchangeCodeForSession` e redireciona para `/aulas`.
