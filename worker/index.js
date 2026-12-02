// Cloudflare Worker: serves the static site and handles the contact form.
// POST /api/contact  ->  emails the enquiry to connect@ (via Cloudflare Email Routing)
import { EmailMessage } from "cloudflare:email";

const FROM = "website@vishalsudhan.com";
const TO = "connect.vishalsudhan@gmail.com"; // verified Email Routing destination
const MAX = { name: 120, company: 160, email: 200, phone: 60, topic: 120, msg: 4000 };

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });

const b64 = (s) => {
  const bytes = new TextEncoder().encode(s);
  let bin = "";
  for (const b of bytes) bin += String.fromCharCode(b);
  return btoa(bin);
};
const encHeader = (s) => `=?UTF-8?B?${b64(s)}?=`;
const clean = (v, n) => String(v ?? "").replace(/\r/g, "").trim().slice(0, n);
const oneLine = (s) => s.replace(/\s+/g, " ");

async function contact(request, env) {
  let d;
  try {
    const type = request.headers.get("content-type") || "";
    d = type.includes("application/json") ? await request.json() : Object.fromEntries(await request.formData());
  } catch {
    return json({ ok: false, error: "bad_request" }, 400);
  }
  // Spam traps: hidden field must be empty, and the form must have been open for 3+ seconds
  if (clean(d.website, 50)) return json({ ok: true });
  const opened = Number(d.t || 0);
  if (opened && Date.now() - opened < 3000) return json({ ok: true });

  const f = {};
  for (const k in MAX) f[k] = clean(d[k], MAX[k]);
  if (!f.name) return json({ ok: false, error: "name" }, 422);
  if (!f.email && !f.phone) return json({ ok: false, error: "contact" }, 422);
  if (f.email && !/^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(f.email)) return json({ ok: false, error: "email" }, 422);

  const page = clean(d.page, 300);
  const subject = `Website enquiry: ${oneLine(f.name)}${f.company ? " (" + oneLine(f.company) + ")" : ""}`;
  const text = [
    `New enquiry from vishalsudhan.com`,
    ``,
    `Name:     ${f.name}`,
    `Company:  ${f.company || "-"}`,
    `Email:    ${f.email || "-"}`,
    `Phone:    ${f.phone || "-"}`,
    `Topic:    ${f.topic || "Not sure yet"}`,
    `Page:     ${page || "-"}`,
    `Country:  ${request.cf?.country || "-"}`,
    ``,
    `Message:`,
    f.msg || "-",
    ``,
    f.email ? `Reply to this email to answer ${f.name} directly.` : `No email given. Contact by phone/WhatsApp.`,
  ].join("\n");

  const headers = [
    `From: ${encHeader("Website enquiry")} <${FROM}>`,
    `To: <${TO}>`,
    f.email ? `Reply-To: ${encHeader(oneLine(f.name))} <${f.email}>` : null,
    `Subject: ${encHeader(subject)}`,
    `Message-ID: <${crypto.randomUUID()}@vishalsudhan.com>`,
    `Date: ${new Date().toUTCString()}`,
    `MIME-Version: 1.0`,
    `Content-Type: text/plain; charset=UTF-8`,
    `Content-Transfer-Encoding: base64`,
  ].filter(Boolean);
  const raw = headers.join("\r\n") + "\r\n\r\n" + b64(text).replace(/.{76}/g, "$&\r\n");

  try {
    await env.SEB.send(new EmailMessage(FROM, TO, raw));
  } catch (e) {
    console.error("send failed", e && e.message);
    return json({ ok: false, error: "send" }, 502);
  }
  return json({ ok: true });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    // One canonical host: www -> apex (permanent)
    if (url.hostname === "www.vishalsudhan.com") {
      url.hostname = "vishalsudhan.com"; url.protocol = "https:";
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === "/api/contact") {
      if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
      return contact(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};
