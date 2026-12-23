<p align="center"><img src="docs/logo.png" alt="Vitapia" width="140"></p>

<h1 align="center">Vitapia</h1>

<p align="center"><b>English</b> · <a href="docs/README.zh-TW.md">繁體中文</a></p>

<p align="center"><b>Ask a crowd, not a chatbot, before you publish.</b></p>

<p align="center">A skill that gives your AI assistant a swarm of simulated Hong Kong people. Test posts, prices and ideas on them, check PR risk, and find out what really works on your own social accounts.</p>

<p align="center">
  <a href="#swarm">Why a swarm</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#engines">Use your own model</a> ·
  <a href="skills/vitapia/SKILL.md">The skill</a> ·
  <a href="#security">Security</a> ·
  <a href="#limits">Honest limits</a> ·
  <a href="https://www.vitapia.app">Your account</a>
</p>

<a id="swarm"></a>
## Why a swarm, when you already have an assistant?

Ask any assistant "would people pay HK$68 for this?" and you get **one** answer: a sensible average, from nobody in particular. Real crowds do not average. The retiree in public housing says no, the young couple in Tseung Kwan O says yes, and the split between them is the thing you need to know.

Vitapia asks them one by one.

| | Your assistant alone | With Vitapia's swarm |
|---|---|---|
| **Who answers** | One model, one voice | Up to thousands of separate simulated people |
| **Who they are** | Whoever the model imagines | Drawn from 196,201 profiles built to match Hong Kong census figures: age, income, housing, district, job, household |
| **What you get** | An opinion | A count: how many, which groups, and why, in their words |
| **Budget** | Easy to forget | Each person has a disposable income, and cannot choose what they cannot afford |
| **Spread** | Tends to pick the same "best" answer each time | Each person also names a second choice and how sure they are, so the crowd does not collapse onto one favourite |
| **Bad answers** | You may never notice | Every answer is checked against your options; invalid ones are asked again |
| **Targeting** | "Imagine you are 25" | Choose age, gender, district, income and housing |
| **Over time** | Starts again each chat | Several rounds, where people see how others chose; results saved and comparable |
| **PR risk** | General knowledge | Compared with real Hong Kong PR cases, with links |

Your assistant is still the one you talk to. It writes the questions, runs the swarm and explains the result. Vitapia gives it the crowd.

Simulated people are not real people: see [honest limits](#limits).

## What it does

| Feature | What you get | Credits |
|---|---|---|
| **Pre-Flight Check** | PR risk and why, likely comments, similar Hong Kong cases, a safer rewrite | 20 |
| **Audience reaction** | A quick panel of simulated people likes, comments on or ignores your draft, and says why (12 people by default, 30 at most) | 1 per person |
| **Go Viral** | More shareable versions that stay safe | 10 |
| **Pulse Check** | The full swarm: survey anywhere from a handful to thousands of simulated Hong Kong people about a product, price or idea, with a report | people x rounds x questions |
| **Own swarm** | The same kind of survey, answered by your own agents or local model | Free |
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
5. **Create a space:** "Create a space for Vitapia." It comes with a ready-made page: tap the people on a Hong Kong street crossing to hear what they think. [Open the file](skills/vitapia/assets/space.html) to see it with made-up data.
6. **Learn from your account:** "Analyse my Instagram and tell me what works."
7. **Check a real draft:** "Run a Pre-Flight Check on this post."
8. **Ask the public:** "Do a small Pulse Check on this price."

Or paste this once:

```text
Set up Vitapia for me with the vitapia skill (https://github.com/ketherchau/vitapia-skill): check the connection, create a space for Vitapia, then help me analyse one of my social accounts, check one draft post and run one small Pulse Check. Go one step at a time, and tell me the price before anything that costs credits.
```

<a id="engines"></a>
## Choose who powers the swarm

Vitapia always picks the people, checks every answer and counts the result. You choose what does the answering.

| | Vitapia's swarm | Your own agents | Your local model |
|---|---|---|---|
| **Best for** | Decisions, large groups, reports | Trying an idea | Using a model you already run |
| **Size** | Thousands of people, several rounds | Up to 200 people, 8 questions, 1 round | Up to 200 people, 8 questions, 1 round |
| **Written report** | Included | Your assistant writes it | Your assistant writes it |
| **Vitapia credits** | People x rounds x questions | Free | Free |
| **You also use** | Nothing | Your own AI allowance | Your computer |
| **Works in** | Any connected app | Any connected app, best with sub-agents | Agents on your computer only |

**Your own agents.** Say: "Run this survey with your own agents, 20 people."

**Your local model.** Start your model in LM Studio, Ollama or any server with an OpenAI-compatible address, then say: "Run this survey on my local model, 20 people." The skill includes a small script that passes each person to your model and sends the answers back.

> **A local model works only if your agent can reach it.** Use an agent that runs on your own computer, such as Claude Code, Codex or Cursor. Web and phone chat apps, Meta Muse and cloud agents cannot see a model on your machine. Vitapia never connects to your model, so you do not need to open it to the internet.

Quality depends on the model that answers, and every result says which one it was. Your survey and the answers are saved in your Vitapia account whichever you choose.

## Just talk to your assistant

| You say | Your assistant does |
|---|---|
| "Is this safe to post?" | Shows the risk, the phrase that causes it, and a rewrite |
| "Which of these two would young renters prefer?" | Shows both to the same simulated audience |
| "Would people pay HK$68 for this?" | Writes a neutral survey, tells you the price, runs it after your yes |
| "Run it on my local model instead" | Finds the model on your computer, and has it answer as each person |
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
