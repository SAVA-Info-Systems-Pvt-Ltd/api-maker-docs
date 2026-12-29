---
title: AI Integration
description: Bring your OpenAI, Claude, Gemini, Grok, Mistral or DeepSeek keys to API Maker - sealed with AES-256-GCM, never sent to a browser, every call with its cost.
keywords: AI integration, AI API integration, call OpenAI from an API, hide AI API key, OpenAI API key, Anthropic API key, Claude, Gemini API key, Grok, xAI, Mistral, DeepSeek, LLM, AI keys, token usage, AI cost, share API keys, API Maker
---

# AI Integration

AI Integration is where you give API Maker the keys of the AI providers you already use. Features of API Maker then use them : [Health Check AI Reporting](/v4/docs/features/ai-reporting.html) first, and the AI Report button of [Analytics](/v4/docs/logs/logs-and-dashboards.html).

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

!!! abstract "In short"
    - Set up one provider or more : OpenAI, Anthropic Claude, Google Gemini, xAI Grok, Mistral AI, DeepSeek.
    - The server seals each key. It never goes back to a browser, and never into git.
    - **Test** asks one short question and shows the answer, the time and the tokens.
    - The root user may share its keys with admins, with a number of tokens a month for each.
    - Every call is logged with its tokens and its cost.

<div class="am-facts" markdown>

| | |
|---|---|
| Where | The root user : `Settings → AI Integration`. An admin : `Dashboard → Testing → AI Integration`, or the user menu. |
| Who | The root user and admins. A developer sets up its own key for the AI Assistant, or uses the keys its admin lends it. |
| Providers | OpenAI, Anthropic, Google Gemini, xAI, Mistral AI, DeepSeek. |
| Keys | Sealed on the server with AES-256-GCM (`passDBEncryptDecrypt`). Never shown again, never in git, never exported. |
| New models | Loaded from each provider's own API with your key : when you save the key, then every day. |
| Costs | Estimated at the prices you write, else the prices from the provider's API (xAI), else the list price of the model. |

</div>

--8<-- "docs/v4/common/screens/ai-keys.html"
## The providers

| Provider | Models offered first | Get a key |
|---|---|---|
| OpenAI | GPT-5.1, GPT-5, GPT-5 mini, GPT-5 nano, GPT-4.1, GPT-4.1 mini, GPT-4o mini | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) |
| Anthropic Claude | Claude Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.1, and the ones before | [platform.claude.com](https://platform.claude.com/settings/keys) |
| Google Gemini | Gemini 3 Pro (preview), 2.5 Pro, 2.5 Flash, 2.5 Flash-Lite | [aistudio.google.com](https://aistudio.google.com/app/apikey) |
| xAI Grok | Grok 4, Grok 4 Fast, Grok 3 mini | [console.x.ai](https://console.x.ai) |
| Mistral AI | Mistral Large, Medium, Small | [console.mistral.ai](https://console.mistral.ai/api-keys) |
| DeepSeek | DeepSeek Chat, DeepSeek Reasoner | [platform.deepseek.com](https://platform.deepseek.com/api_keys) |

### New models load by themselves

API Maker asks each provider which models your key reaches. It does this when you save the key, and again every day. A new model then shows in the model lists, after the models of the list above, marked **new**. No update of API Maker is needed.

- Press **List models** in the dialog of a provider to ask now.
- Only models which write text are shown. Models for pictures, voice, video and embeddings are left out.
- A model the provider is retiring is marked **being retired**.
- When the provider cannot be reached, the last list stays. API Maker tries again 3 hours later.

Where the price of a model comes from :

| Provider | Price of a new model |
|---|---|
| xAI | From the xAI API, for every model. These prices also replace the list prices. |
| OpenAI, Anthropic, Google, Mistral AI, DeepSeek | Their APIs give no prices. A dated version of a listed model (`gpt-5-2025-08-07`, `claude-haiku-4-5-20251001`) and a Mistral alias take the list price of that model. Any other new model shows **price not known** : write its prices under **Advanced**. |

Only lists loaded from the provider's own address count for prices. A gateway you write under **Advanced** never sets a price.

You can also write any model id by hand.

## Set up a provider

1. Press **Set up** on the tile of the provider.
2. Paste its **API key**.
3. Choose the **model**. The dialog shows its prices and how much it reads.
4. Press **Test**. API Maker asks one short question with these settings, before anything is saved. You see the answer, the time and the tokens.
5. Press **Save**.

--8<-- "docs/v4/common/screens/ai-key-dialog.html"

| Setting | What it does |
|---|---|
| API key | Sealed on the server as soon as it is saved. To change it, write another one. Empty keeps the one you have. |
| Model | The model the features use. The default one is good for reports : fast and not expensive. |
| Thinking effort | For the thinking models of OpenAI and Anthropic : Low, Medium or High. More effort gives a deeper analysis and costs more tokens. |
| Longest answer | The most tokens an answer may have, thinking included. A report needs about 1,500. Keep room for the thinking of reasoning models. |
| Wait at most | How long a call may take before it is given up. |
| On | Off, nothing uses the provider. Its key stays. |
| The default provider | Used when a feature or a report names no provider. |
| Address (Advanced) | Another address which speaks the same API : a gateway or a proxy of your company. Empty for the API of the provider. |
| Your prices (Advanced) | US dollars for a million tokens, when your contract is not the list price. They make the estimates, never a bill. |

!!! tip "Which model for reports ?"
    A health report reads a few thousand tokens and writes a few hundred words. A fast model is enough : GPT-5 mini, Claude Sonnet 5.5 or Haiku 5.5, Gemini 2.5 Flash, Mistral Medium, DeepSeek Chat. Take a larger model when you want a deeper analysis.

## A model in your own API { #your-api }

The keys of this page are for the features of API Maker. An API of your own calls a model with a key of its own, so you see what each one costs. Your app then never holds the key.

**1. Keep the key** in the [default secret](/v4/docs/secrets/secrets.html) of the account : `ai: { key: 'sk-…' }`.

**2. Write a custom API.** This one writes a sentence for a product :

```typescript title="POST /product-text" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    // Each app gets 20 texts a day : every one costs money
    const app = g.req.auth.authAMUser?.username;
    await g.sys.system.rateLimit({ key: `ai:${app}`, maxCalls: 20, windowSeconds: 86400, throwIfLimited: true });

    const answer = await fetch('https://api.openai.com/v1/chat/completions', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${await g.sys.system.getSecret('ai.key')}`,
        },
        body: JSON.stringify({
            model: 'gpt-5-mini',
            messages: [
                { role: 'system', content: 'Write one sentence for a shop. Promise nothing about price or delivery.' },
                { role: 'user', content: g.req.body.product },
            ],
        }),
        signal: AbortSignal.timeout(30_000),
    });

    if (!answer.ok) {
        g.logger.error(`The model answered ${answer.status} : ${await answer.text()}`);
        throw [{ code: 500, message: 'No text right now. Please try again in a minute.' }];
    }
    const { choices, usage } = await answer.json() as any;
    return { text: choices[0].message.content, tokens: usage.total_tokens };
}
module.exports = main;
```

**3. Call it** as any other API :

```json
// POST /api/custom-api/admin/product-text   { "product": "Desk lamp, warm white, 40 cm" }
{
  "success": true,
  "statusCode": 200,
  "data": { "text": "A warm light for the evenings you read a little longer.", "tokens": 52 }
}
```

**4. See the limit at work.** Lines 4 to 6 give each app 20 texts a day. The next call gets :

```json
{
  "success": false,
  "statusCode": 429,
  "errors": [{
    "code": 429,
    "message": "Too many calls : the limit 'ai:default' of the code allows 20 calls per day. Try again in 15870 seconds.",
    "retryAfterSeconds": 15870
  }]
}
```

We ran this code against a stand-in which answers in the shape of the provider, so the text above is no real answer of a model.

- **Mistral AI and DeepSeek take the same request** : `https://api.mistral.ai/v1/chat/completions` and `https://api.deepseek.com/chat/completions`, with a model of theirs.
- **Claude and Gemini** have a request of their own. Their packages write it for you : `@anthropic-ai/sdk` and `@google/genai`. Add one on [Sandbox Settings](/v4/docs/settings/sandboxSettings.html).
- **Never put the text of a visitor into the instructions.** Here it is a message of the role `user`, and the rules are in the role `system`.
- More about limits in code : [Rate limiting](/v4/docs/features/rate-limiting.html#limits-from-code).

## Share the keys of the root user

The root user may share its keys with admins. An admin then uses them when it has no key of its own.

- **Share with** : nobody, every admin, or the admins you choose.
- **Providers** : the providers you share. Empty shares every provider you set up.
- **Tokens a month** : the most tokens each admin may use of your keys in a month (UTC). 0 means no limit. A call which would go over the limit is refused before it is sent, and the admin is told why.

The page shows how many tokens each admin used of your keys this month. The log of the calls of the root user lists these calls too : you pay for them.

An admin sees on its own page whether the root user shares its keys, which providers, and how much of the month is used. **Use them when I have no key of my own** turns them off for its account. Its own key always comes first.

## Keys for developers { #developers }

The [AI Assistant](/v4/docs/features/ai-assistant.html) gives each developer chats of their own. A developer needs a key for them.

- **An admin may lend its keys.** Turn on **Developers may use my keys**, and set the **Tokens a month** each developer may use. 0 means no limit. A call which would go over the limit is refused, and the developer is told why.
- **A developer may set up its own key** on the same page. Its own key always comes first.

## What is logged

Every call to a provider is a row of the log : the test of a key, a report, a preview, the AI Report of Analytics. Read it in [Health Check AI Reporting → AI calls](/v4/docs/features/ai-reporting.html#ai-calls).

| Field | What it says |
|---|---|
| Tokens | Read, written, the thinking among them, the ones read from the cache of the provider. |
| Estimate | The tokens read, as API Maker estimated them before the call. |
| Cost | At the prices of the model : the list price, or yours. |
| Status | Answered, cut short (the longest answer was reached), declined by the model, failed, over budget. |
| Time | How long it took, every try included. A busy provider is tried once more. |
| Key | Your own key, or a key the root user shares. |

## Where it is kept

| What | Where |
|---|---|
| The settings of each person | `am_ai_integrations` of the main database. The whole document is sealed, only its owner and its date are in the clear. |
| The log of the calls | `am_ai_calls` of the database of the logs (or the main database), kept 90 days by default. |

None of them is part of a commit or a pull of [git](/v4/docs/Git/git.html), nor of an export of the settings. The keys stay on the servers of the installation.

!!! warning "Keys are secrets"
    Make a key for API Maker alone, with a spending limit at the provider. Remove it at the provider when you stop using it.

## Related

- [Health Check AI Reporting](/v4/docs/features/ai-reporting.html) : reports by mail, written by AI.
- [Logs and dashboards](/v4/docs/logs/logs-and-dashboards.html) : the numbers Analytics collects, and its AI Report button.
