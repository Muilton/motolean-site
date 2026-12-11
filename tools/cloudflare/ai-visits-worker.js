// MotoLean site: counts visits of AI crawlers, AI assistants and search engines.
//
// Crawlers do not run JavaScript, so the Umami script on the page never sees them.
// This Cloudflare Worker sits in front of GitHub Pages (route motolean.app/*), passes
// every request through unchanged and, when the User-Agent is a known bot, sends one
// event to Umami Cloud in the background. People are not touched: their visits are
// counted by the Umami script as before. Nothing is stored here; the event holds the
// bot's name, the page path, the response status and the country Cloudflare reports.
//
// Deploy: Cloudflare dashboard → Workers & Pages → Create → Worker "motolean-ai-visits",
// paste this file, Deploy; then Settings → Domains & Routes → Add route
// "motolean.app/*" (zone motolean.app), failure mode "Fail open". See tools/cloudflare/README.md.

const UMAMI_URL = "https://gateway.umami.is/api/send";
const UMAMI_WEBSITE = "f6e3da22-f4b6-42c2-b751-bf8875ed9d1b";
const HOST = "bots.motolean.app"; // a separate hostname keeps bots apart from people in Umami

// [pattern in User-Agent, name, operator, kind]
// kind: "AI assistant" — fetched live because a person asked an assistant;
//       "AI search"    — indexed for answers in AI search;
//       "AI training"  — collected for model training;
//       "Search engine" — classic search crawlers (they also feed Google AI Overviews,
//                         Gemini and Copilot; Google-Extended and Applebot-Extended are
//                         robots.txt tokens only and never appear as a User-Agent).
const BOTS = [
  [/ChatGPT-User/i, "ChatGPT-User", "OpenAI", "AI assistant"],
  [/ChatGPT Agent|ChatGPT-Agent/i, "ChatGPT Agent", "OpenAI", "AI assistant"],
  [/Claude-User/i, "Claude-User", "Anthropic", "AI assistant"],
  [/Perplexity-User/i, "Perplexity-User", "Perplexity", "AI assistant"],
  [/MistralAI-User/i, "MistralAI-User", "Mistral", "AI assistant"],
  [/Google-Agent|Gemini-Deep-Research|Google-NotebookLM/i, "Google AI agent", "Google", "AI assistant"],
  [/DuckAssistBot/i, "DuckAssistBot", "DuckDuckGo", "AI assistant"],
  [/OAI-SearchBot/i, "OAI-SearchBot", "OpenAI", "AI search"],
  [/Claude-SearchBot/i, "Claude-SearchBot", "Anthropic", "AI search"],
  [/PerplexityBot/i, "PerplexityBot", "Perplexity", "AI search"],
  [/YouBot/i, "YouBot", "You.com", "AI search"],
  [/GPTBot/i, "GPTBot", "OpenAI", "AI training"],
  [/ClaudeBot|anthropic-ai/i, "ClaudeBot", "Anthropic", "AI training"],
  [/Meta-ExternalAgent|meta-externalfetcher/i, "Meta-ExternalAgent", "Meta", "AI training"],
  [/CCBot/i, "CCBot", "Common Crawl", "AI training"],
  [/Bytespider/i, "Bytespider", "ByteDance", "AI training"],
  [/Amazonbot/i, "Amazonbot", "Amazon", "AI training"],
  [/Applebot/i, "Applebot", "Apple", "Search engine"],
  [/cohere-ai|cohere-training/i, "cohere-ai", "Cohere", "AI training"],
  [/Diffbot/i, "Diffbot", "Diffbot", "AI training"],
  [/Googlebot|Google-InspectionTool|GoogleOther/i, "Googlebot", "Google", "Search engine"],
  [/bingbot|BingPreview/i, "Bingbot", "Microsoft", "Search engine"],
  [/YandexBot|YandexAdditional/i, "YandexBot", "Yandex", "Search engine"],
  [/DuckDuckBot/i, "DuckDuckBot", "DuckDuckGo", "Search engine"],
];

// Only pages and the files meant for agents, not every image and font.
const COUNTED = /(^\/$|\/$|\.html$|\.txt$|\.xml$|\/[^.\/]+$)/;

function classify(request) {
  const ua = request.headers.get("user-agent") || "";
  for (const [re, name, operator, kind] of BOTS) if (re.test(ua)) return { name, operator, kind };
  return null;
}

async function report(request, response, bot) {
  const url = new URL(request.url);
  const body = {
    type: "event",
    payload: {
      website: UMAMI_WEBSITE,
      hostname: HOST,
      url: url.pathname,
      language: "",
      referrer: "",
      name: bot.kind,
      data: {
        bot: bot.name,
        operator: bot.operator,
        path: url.pathname,
        status: response.status,
        country: (request.cf && request.cf.country) || "",
      },
    },
  };
  await fetch(UMAMI_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json", "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" },
    body: JSON.stringify(body),
  });
}

export default {
  async fetch(request, env, ctx) {
    ctx.passThroughOnException();
    const response = await fetch(request);
    try {
      const bot = request.method === "GET" || request.method === "HEAD" ? classify(request) : null;
      if (bot && COUNTED.test(new URL(request.url).pathname)) ctx.waitUntil(report(request, response, bot).catch(() => {}));
    } catch (e) {}
    return response;
  },
};
