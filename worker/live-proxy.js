// Malý server zdarma (Cloudflare Worker) mezi stránkou tikety.html a PitchAPI.
// Proč: PitchAPI nepovoluje volání přímo z prohlížeče (CORS) a klíč nesmí být ve veřejné stránce.
// Worker drží klíč jako tajemství (PITCHAPI_KEY), pouští jen GET /live/<id zápasu> a odpověď drží 10 s,
// takže i když stránku otevře víc lidí, do PitchAPI jde nejvýš 1 dotaz na zápas za 10 s (limit free: 60/min).

const ALLOWED = ["https://bena23022008.github.io"];
const TTL_MS = 10000;
const cache = new Map(); // id -> {t, status, body}

function cors(origin) {
  return {
    "Access-Control-Allow-Origin": ALLOWED.includes(origin) ? origin : ALLOWED[0],
    "Access-Control-Allow-Methods": "GET, OPTIONS",
    "Vary": "Origin",
  };
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const h = cors(origin);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: h });
    if (request.method !== "GET") return new Response("method", { status: 405, headers: h });
    const url = new URL(request.url);
    if (url.pathname === "/" || url.pathname === "/health") {
      return new Response("ok", { headers: { ...h, "Content-Type": "text/plain" } });
    }
    const m = url.pathname.match(/^\/live\/(m_[A-Za-z0-9]{3,16})$/);
    if (!m) return new Response("not found", { status: 404, headers: h });
    const id = m[1];
    const now = Date.now();
    let hit = cache.get(id);
    if (!hit || now - hit.t > TTL_MS) {
      const up = await fetch(`https://api.pitchapi.dev/v1/matches/${id}/live`, {
        headers: { "X-API-KEY": env.PITCHAPI_KEY, "User-Agent": "betting-bot-live/1.0" },
      });
      hit = { t: now, status: up.status, body: await up.text() };
      if (up.status === 200 || up.status === 503) cache.set(id, hit);
      if (cache.size > 200) cache.clear();
    }
    return new Response(hit.body, {
      status: hit.status,
      headers: { ...h, "Content-Type": "application/json", "Cache-Control": "public, max-age=10" },
    });
  },
};
