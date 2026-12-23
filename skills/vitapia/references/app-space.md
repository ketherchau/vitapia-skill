# Building a Vitapia app space

For hosts that can build a page or app with storage, such as Meta Muse. Skip it in a plain chat. The queue and refresh patterns come from a live install of a sister skill.

## Set up, in order

1. Prove the connection with `get_status`, before you build anything.
2. Create the space, named **Vitapia**, and put this skill's address in its instructions.
3. Build the page with made-up data and check every screen on a phone width.
4. Replace the made-up data with a first snapshot from `get_status` and `list_results` (both free).
5. Continue with onboarding in the skill: account report first, then one Pre-Flight Check.

If your host cannot add a custom connector, say so. Do not build a page that only looks connected.

## Actions: queue and trigger

A page usually cannot call Vitapia itself. A tap adds a queued row and **starts the agent at once**; a periodic check is only the fallback.

- Row: `{id, kind, input, maxCredits, status, resultId, error, createdAt, completedAt}`.
- Kinds: `preflight`, `reaction`, `viral`, `pulse`, `analyse`, `forecast`, `refresh`.
- For anything paid, the confirm step shows what will run, the price and the credits left after. The tap on Run is the user's yes for that amount: store it as `maxCredits` and pass exactly that as `max_credits`.
- Take each row once: set `status` to `running` before calling the tool, so two agent runs cannot both pay for it.
- Show pending, then done or the real reason it failed. Never fake success.
- **Never retry a paid row whose outcome is unknown.** Call `list_results`, find the run by its time and text, and attach that result.
- Render done from the action row, not from a newer snapshot.
- Poll the store every few seconds while something is pending, about every minute otherwise. Do not rely on `document.visibilityState`; some app webviews report hidden while visible.

A Pulse Check runs in the background: save the `id` in `resultId` as soon as it comes back, keep the row `running`, and call `get_result` about every 30 seconds until it is `Completed` or `Failed`.

An own-swarm run (`start_own_swarm`) can be queued too, as kind `ownSwarm` with engine `agent`. Offer the local model only if the host's agent can run commands on the user's own computer; a hosted app cannot. Label the result with `answered_by`.

## Snapshot and storage

The agent writes, the page reads:

`{account, credits, prices, next, results, report, plan, log, updatedAt}`

- `account`: name and plan only. `results`: the latest 20, short. Fetch a full one with `get_result` when the user opens it.
- `report`: the parts of `analyze_account` you show, with your written text and the date. `plan`: this week's posts. `log`: forecast against what really happened.
- The post history the user gave you may stay in the space so that monthly runs only add new posts. Ask first, and give them a Delete button.
- **Never store** passwords, API keys, tokens, cookies, or names of followers or commenters.
- Post text, comments and quotes are plain text, never markup or links.

## Refresh

- Session start: `get_status` and `list_results`, then write the snapshot with a new `updatedAt`. The page redraws when that changes.
- After each run, update only what changed.
- Vitapia sends no push alerts. If the host has scheduled runs and the user said yes, a weekly run may use `get_status`, `list_results`, `analyze_account` and `forecast_posts` only. A schedule never spends credits.
- On a rate limit, keep the old snapshot, show its age, and try once after the time given.

## Screens

| Screen | Shows |
|---|---|
| **Home** | Credits, last result, the one next step, what is running |
| **Check a post** | Text, platform, picture, price; then verdict, reasons, rewrite, similar cases |
| **Ask the public** | Scenario, questions, audience, size, live price; then progress and bars per answer |
| **My account** | Report: findings by goal, heatmap with counts, best and weakest posts, how sure |
| **Plan** | This week's posts with forecast ranges, experiments, forecast against result |

- Work out the live price in the page from `prices`: people x rounds x questions for a Pulse Check. The server has the last word.
- Label simulated results "Simulated audience" on the card itself, not in a footnote.
- Show a section only when there is data. An empty screen offers one action, not sample numbers.
- Show evidence in words ("Strong", "Worth testing") as well as colour. Buttons at least 44 px high.

## Testing

Use made-up data in the page to check the interface, clearly marked, and remove it before the user sees the space. Do not test with paid tools: they spend the user's credits. `get_status`, `list_results` and `analyze_account` are free and safe to test with.
