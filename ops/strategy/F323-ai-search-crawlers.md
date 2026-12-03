# F323 AI search assistants and our robots.txt

Read 3 Dec 2026: OpenAI's crawler documentation (developers.openai.com/api/docs/bots): "OAI-SearchBot is for search" and "A site must allow OAI-SearchBot in its robots.txt file"; "ChatGPT-User" visits on a user's request; GPTBot crawls for training. Checked the live site: robots.txt is "User-agent: * / Allow: / / Disallow: /t/" with the sitemap; the Medicare guide carries no noindex (meta robots only "max-image-preview:large") and no X-Robots-Tag; requests with the user agents of OAI-SearchBot, ChatGPT-User, GPTBot, PerplexityBot, Google-Extended and ClaudeBot all received 200 and the full page (37,955 bytes).

## Result
Clean: nothing blocks AI search assistants from reading and citing the guides. /t/ (the tracking path) is the only disallowed path, as intended. Whether to allow training crawlers is a policy choice for Joseph, not a fault; it is allowed today and costs nothing for reach.

Verdict: drop (clean).
