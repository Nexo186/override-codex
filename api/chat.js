// Vercel serverless proxy: browser -> /api/chat -> Groq (key stays server-side)
const GROQ_URL = "https://api.groq.com/openai/v1/chat/completions";

module.exports = async (req, res) => {
  if (req.method !== "POST") {
    res.status(405).json({ error: "method_not_allowed" });
    return;
  }

  const apiKey = process.env.GROQ_API_KEY;
  if (!apiKey) {
    // Frontend falls back to Pollinations when Groq is not configured.
    res.status(503).json({ error: "groq_not_configured" });
    return;
  }

  const body = await new Promise((resolve) => {
    if (req.body && typeof req.body === "object") return resolve(req.body);
    let data = "";
    req.on("data", (c) => (data += c));
    req.on("end", () => {
      try { resolve(data ? JSON.parse(data) : {}); }
      catch { resolve({}); }
    });
  }).catch(() => ({}));

  const messages = Array.isArray(body.messages) ? body.messages : [];
  if (!messages.length) {
    res.status(400).json({ error: "messages_required" });
    return;
  }

  const safeMessages = messages.slice(-20).map((m) => ({
    role: m.role === "assistant" ? "assistant" : m.role === "system" ? "system" : "user",
    content: String(m.content || "").slice(0, 4000),
  }));

  const model = process.env.GROQ_MODEL || "qwen/qwen3.8-27b";

  try {
    const upstream = await fetch(GROQ_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${apiKey}`,
      },
      body: JSON.stringify({
        model,
        messages: safeMessages,
        temperature: Math.min(1, Math.max(0, Number(body.temperature ?? 0.8))),
        max_tokens: Math.min(800, Math.max(50, Number(body.max_tokens ?? 200))),
        // Reasoning models (e.g. openai/gpt-oss-*) need a low effort setting to answer promptly.
        ...(model.includes("gpt-oss") ? { reasoning_effort: "low" } : {}),
      }),
    });
    const data = await upstream.json().catch(() => ({}));
    res.status(upstream.status).json(data);
  } catch (err) {
    res.status(502).json({ error: "groq_unreachable", detail: String(err && err.message || err) });
  }
};
