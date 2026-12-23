# Building the Vitapia space

For hosts that can build a page or app with storage, such as Meta Muse. Skip it in a plain chat.

**The page is already made: [`assets/space.html`](../assets/space.html).** One file, nothing to install, nothing loaded from elsewhere. Use it as it is and connect it; do not design one from scratch. It has a Hong Kong street crossing whose simulated people walk in and say what they think when tapped, survey answers drawn as crowds, a pedestrian signal for the verdict, a timing heatmap you can tap, light and dark, English and Traditional Chinese.

## Set up, in order

1. Prove the connection with `get_status`, before you build anything. If your host cannot add a custom connector, say so. Do not publish a page that only looks connected.
2. Create the space, named **Vitapia**, and put this skill's address in its instructions.
3. Copy `assets/space.html` in whole. Open it: without a connection it runs on made-up data and says so in a bar at the top. Check it at phone width.
4. Connect it with `window.vitapiaHost` (next section). The bar goes away and the made-up data is no longer used.
5. Write the first snapshot from `get_status` and `list_results` (both free). Fetch the newest finished run with `get_result`, so that the people on the crossing have something to say.
6. Tell the user in one line what to tap first, then continue with onboarding in the skill.

If your host only takes React or another framework, port the page and keep its look, words and rules.

## Connect the page

Define this before the page's own script. Use your host's storage; the page needs nothing else.

```html
<script>
window.vitapiaHost = {
  read: async () => ({ snapshot, rows }),  // the latest snapshot and the action rows
  enqueue: async (row) => {},              // save the row AND start the agent now; throw if it was not saved
  seen: async (resultId) => {},            // the user opened a new result: clear its isNew
  setLocale: async (locale) => {},         // the user tapped the language button: save it as snapshot.locale
  ownSwarm: true,                          // false hides "My own agents"
};
</script>
```

Never put an access token, key or run token in the page, in a row or in the snapshot. The agent talks to Vitapia; the page does not.

### Snapshot: the agent writes, the page reads

| Field | Content |
|---|---|
| `locale` | Leave out, so the page follows the device. Set `en-US` or `zh-HK` only when the user asks you for that language or taps the button |
| `credits`, `prices`, `links` | As `get_status` returns them |
| `next` | One short sentence: the next useful step |
| `results` | Newest first, up to 20: `{id, tool, title, at, isNew, data}` |
| `report` | What `analyze_account` returned, plus `platform`, `at` and `summary` (your two sentences) |
| `plan` | `{publish_at, format, text, forecast, actual}`: `forecast` is one entry of `forecasts` from `forecast_posts`, `actual` is filled in later, e.g. `{"views": 2650}` |
| `updatedAt` | Change it on every write; the page redraws when it changes |

- `tool` is the tool's name (`preflight_check`, `simulate_reaction`, `run_pulse_check`, `start_own_swarm`, `go_viral`). `data` is what the tool or `get_result` returned, unchanged. Do not reshape or round it.
- `title` is the question asked or the start of the post, in the user's words.
- Set `isNew: true` on a run that has just finished.
- **Never store** the account email, passwords, keys, tokens, cookies, or names of followers or commenters.
- The post history the user gave you may stay in the space so that monthly runs only add new posts. Ask first, and give them a way to delete it.

### Language

- The page opens in the device's language: Traditional Chinese for any Chinese setting, otherwise English.
- The button at the top switches it at once and is remembered on that device. Asking you works too: set `locale` in the snapshot. The latest choice wins.
- Write `next`, `summary`, titles and errors in the language the page shows. After a switch, rewrite `next`, `summary` and errors in the new language. Keep quotes, posts and survey questions in their original language.
- Another language, for example Japanese: the page's words are pairs inside `L('English', '中文')`. If the user asks for one, or their device uses one, offer to add it. Translate every pair, keep numbers and names, and check it at phone width.

### Rows: a tap queues, the agent runs

A tap adds a row and **starts the agent at once**; a periodic check is only the fallback.

`{id, tool, input, maxCredits, status, resultId, progress, error, createdAt, completedAt}`

1. Take each row once: set `status` to `running` before calling the tool, so two agent runs cannot both pay for it.
2. Call `tool` with `input` as it is. For paid tools add `max_credits` = `maxCredits`: the user saw that price and tapped Run, so do not ask again and never raise it. `start_own_swarm` is free and takes no `max_credits`.
3. Pulse Check: save the `id` in `resultId` at once, call `get_result` about every 30 seconds, and copy `progress` (`{completed, total}`) into the row. The page shows it as a moving bar.
4. Done: add the result to the snapshot first, then set the row to `done` with `completedAt`.
5. Failed: set `failed` and put the real reason in `error`, in the user's language, with whether credits were charged. Never fake success.
6. **Never retry a paid row whose outcome is unknown.** Call `list_results`, find the run by its time and text, and attach that result.

Own swarm: the page offers "My own agents" (engine `agent`). Answer the people as in [own-swarm.md](own-swarm.md). Offer the local model only if you can run commands on the user's own computer; a hosted app cannot. Set `ownSwarm: false` if you cannot answer as the people yourself.

Remove a picture or video from its row once the run is done; it is large and no longer needed.

## Refresh

- Session start: `get_status` and `list_results`, then a new snapshot. After each run, update only what changed.
- The page reads every 4 seconds while something runs, otherwise every minute, and never redraws while the user is typing.
- Vitapia sends no push alerts. If the host has scheduled runs and the user said yes, a weekly run may use `get_status`, `list_results`, `get_result`, `analyze_account` and `forecast_posts` only. A schedule never spends credits.
- On a rate limit, keep the old snapshot and try once after the time given.

## If you change the look

Keep it lively, but let every moving or drawn thing mean something.

- **The crossing is the one big idea.** It only speaks real quotes from the newest result. No quotes yet: the people walk in and stay silent. Never write lines for them.
- **People, not plain bars:** each figure in an answer is one person, or the number the page states.
- **The signal:** green for low risk, amber for medium, red for high and critical, always with the words beside it.
- **Movement:** people walk in once, and pace while a run is on. Nothing else moves by itself, and all of it stops when the device asks for reduced motion.
- **Colour:** change the values at the top of the file, in all three places (light, dark by device, dark by choice). Keep text contrast at 4.5:1 or more, and never use colour alone to say something.
- Keep buttons 44 px high, the page free of sideways scrolling at 375 px, and "Simulated audience" on every result.
- Forecasts always show their range. Heatmap squares with fewer than 3 posts stay grey.
- Post text, comments and quotes go in as plain text, never as markup or links.

## Test before you hand it over

Use the built-in made-up data for the look, then the free tools (`get_status`, `list_results`, `get_result`, `analyze_account`) for the connection. Do not test with paid tools: they spend the user's credits. Check that:

1. The made-up data bar is gone and the credits match `get_status`.
2. Tapping a person shows a quote from the newest result.
3. Run shows the price first, and one tap makes one row.
4. A row you set to `failed` shows your reason.
5. It works on a phone, in dark mode and in the user's language.
