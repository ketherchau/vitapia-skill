<p align="center"><img src="docs/logo.png" alt="Vitapia" width="140"></p>

<h1 align="center">Vitapia</h1>

<p align="center"><b>English</b> · <a href="docs/README.zh-TW.md">繁體中文</a></p>

<p align="center"><b>Know how a post will land before you publish it.</b></p>

<p align="center">A skill for your AI assistant. Check posts for PR risk, ask a simulated Hong Kong audience, and find out what really works on your own social accounts, right in your chat.</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="skills/vitapia/SKILL.md">The skill</a> ·
  <a href="#security">Security</a> ·
  <a href="#limits">Honest limits</a> ·
  <a href="https://www.vitapia.app">Your account</a>
</p>

## What it does

| Feature | What you get | Credits |
|---|---|---|
| **Pre-Flight Check** | PR risk and why, likely comments, similar Hong Kong cases, a safer rewrite | 20 |
| **Audience reaction** | Up to 30 simulated people like, comment on or ignore your draft, and say why | 1 per person |
| **Go Viral** | More shareable versions that stay safe | 10 |
| **Pulse Check** | A survey of a simulated Hong Kong population about a product, price or idea | people x rounds x questions |
| **Account report** | What earns views, comments, shares and saves on *your* account, with a weekly plan | Free |
| **Post forecast** | Expected range for each draft and time, and how accurate the method was on your past posts | Free |

New accounts get free welcome credits once the email address is verified.

<a id="quick-start"></a>
## Quick start

| Setup | Best for | How to start |
|---|---|---|
| **Any MCP chat app** | Claude, Meta Muse and others that accept a custom connector | Add the connector `https://www.vitapia.app/api/mcp` |
| **Coding and terminal agents** | Claude Code, Codex, Cursor | `npx skills add ketherchau/vitapia-skill` |
| **Claude Code, direct MCP** | One-line setup | `claude mcp add --transport http vitapia https://www.vitapia.app/api/mcp` |

The skill teaches your assistant how to use Vitapia; the connector gives it access. You want both.

> **Safe sign-in:** you sign in on Vitapia's own page and choose what your assistant may do. **Never paste your password or API key into a chat.**

## Get started, step by step

Say each step to your assistant as it is.

1. **Install the skill:** `npx skills add ketherchau/vitapia-skill`
2. **Connect:** add the connector `https://www.vitapia.app/api/mcp`, then sign up or sign in.
3. **Verify your email** to receive your welcome credits.
4. **Test the connection:** "Check my Vitapia status."
5. **Create a space:** "Create a space for Vitapia."
6. **Learn from your account:** "Analyse my Instagram and tell me what works."
7. **Check a real draft:** "Run a Pre-Flight Check on this post."
8. **Ask the public:** "Do a small Pulse Check on this price."

Or paste this once:

```text
Set up Vitapia for me with the vitapia skill (https://github.com/ketherchau/vitapia-skill): check the connection, create a space for Vitapia, then help me analyse one of my social accounts, check one draft post and run one small Pulse Check. Go one step at a time, and tell me the price before anything that costs credits.
```

## Just talk to your assistant

| You say | Your assistant does |
|---|---|
| "Is this safe to post?" | Shows the risk, the phrase that causes it, and a rewrite |
| "Which of these two would young renters prefer?" | Shows both to the same simulated audience |
| "Would people pay HK$68 for this?" | Writes a neutral survey, tells you the price, runs it after your yes |
| "What works on my account?" | Reads your posts with you and writes a detailed report |
| "When should I post this?" | Compares times using your own history, and says how sure it is |
| "Plan my week" | Days, times, formats, topics and first lines, with two experiments |
| "How did last week go?" | Compares real results with the forecast |

It answers in your language.

## Your account report

Your assistant reads your posts from an export file, your own signed-in browser, screenshots, or a list you paste. Facebook, Instagram, Threads, Xiaohongshu, TikTok, LinkedIn and X all work, as long as the numbers can be seen.

- **By goal.** The posts that get seen are often not the ones people save. The report treats views, likes, comments, shares and saves separately.
- **Fair.** Each post is compared with posts from the same period, so growth does not make recent posts look better than they are.
- **Careful with timing.** "3pm works best" may only mean that you post videos at 3pm. The report checks, and tells you.
- **Honest about chance.** Findings are marked strong or worth testing. With too few posts, it says so.
- **Useful.** It ends with what to keep, start and stop, a weekly plan, and experiments that settle what is still open.

You need at least 10 posts for a report and 15 for a forecast; 50 or more is better.

<a id="security"></a>
## Security

- **You decide what it may do:** reading only, or also running checks that use credits.
- **A price limit on every run:** your assistant must state the most it may spend. If a run costs more, nothing runs and nothing is charged. Failed runs are refunded.
- **It drafts, you publish.** The skill tells your assistant never to post, like, follow or message on your accounts, and never to work around a login or CAPTCHA.
- **Your post history is not stored** by the account report or forecast. Pre-Flight Checks, reactions and Pulse Checks are saved in your Vitapia account.
- **Disconnect any time** at Vitapia, API & Docs. It takes effect at once.

<a id="limits"></a>
## Honest limits

- **Simulated people are not real people.** They are built from Hong Kong population data. Use them to find problems and compare options, and check big decisions with real customers.
- **No one can promise a viral post.** Forecasts give a range, and cannot judge how good your writing or picture is.
- **Patterns are not proof.** The report shows what went together in your past posts. The experiments show what causes what.
- **A clean check is not legal advice.**
- **Your AI provider sees your chat** with your assistant.
