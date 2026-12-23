#!/usr/bin/env python3
"""Answer a Vitapia own-swarm run with a model on this computer (LM Studio, Ollama, llama.cpp, vLLM, ...).

Needs Python 3.8+ and nothing else. Works with any OpenAI-compatible server.

  Look for a model:   python3 local_swarm.py --check
  Answer a run:       VITAPIA_RUN_TOKEN=vswarm_... python3 local_swarm.py --run-url https://www.vitapia.app/api/swarm/SIM-... --model NAME

run_url and run_token come from the start_own_swarm tool. Safe to stop and start again: people who answered are skipped.
The model gets the prompts from this script. Vitapia only receives the answers and never connects to your model.
"""
import argparse, json, os, re, sys, time
import urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

SERVERS = ["http://localhost:1234/v1", "http://localhost:11434/v1", "http://localhost:8080/v1", "http://localhost:8000/v1"]


def http(url, body=None, token=None, timeout=60):
    headers = {"Content-Type": "application/json", "User-Agent": "vitapia-local-swarm/1"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None if body is None else json.dumps(body).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=timeout) as res:
        return json.load(res)


def vitapia(url, token, body=None):
    for attempt in range(6):
        try:
            return http(url, body, token)
        except urllib.error.HTTPError as e:
            text = e.read().decode(errors="replace")
            if e.code != 429 and e.code < 500:
                sys.exit(f"Vitapia refused ({e.code}): {text}")
            wait = int(e.headers.get("Retry-After") or 5 * (attempt + 1))
        except (urllib.error.URLError, TimeoutError):
            wait = 5 * (attempt + 1)
        time.sleep(min(wait, 60))
    sys.exit("Vitapia is not answering. Run the same command again later: nothing is lost.")


def models(url, key):
    return [m["id"] for m in http(url + "/models", token=key, timeout=5).get("data") or []]


def find_servers(urls, key):
    found = {}
    for url in urls:
        try:
            found[url] = models(url, key)
        except (OSError, ValueError):
            pass
    return found


def read_answers(text):
    """The answers in a model's reply, without its reasoning or code fences."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    parsed = json.loads(text[text.index("{"):text.rindex("}") + 1])
    if not isinstance(parsed.get("answers"), list):
        raise ValueError('the reply has no "answers" list')
    return parsed["answers"]


CHINESE = re.compile(r"[\u3400-\u9fff]")


def weak(answers):
    """What is wrong with the reasons, or None. Vitapia checks the choices; a poor reason would only show up in the quotes."""
    rows = [(str(x.get("choice")), str(x.get("reasoning") or "").strip(" \"'.\n")) for x in answers if isinstance(x, dict)]
    if any(not reason for _, reason in rows):
        return "some answers have no reasoning"
    if any(CHINESE.search(choice) and not CHINESE.search(reason) for choice, reason in rows):
        return "the reasoning must be in Chinese, like the questions"
    if len(rows) >= 3 and len({reason for _, reason in rows}) <= len(rows) // 2:
        return "the same reasoning was repeated for different questions; give each answer its own"
    return None


def answer(person, survey, a, token):
    """None if the person's answers were stored, "weak" if they were stored with poor reasons, else the problem."""
    prompt = person["persona"] + "\n\n" + survey.replace("{{disposable_income}}", str(person["disposable_income"]))
    note = ""
    for attempt in range(3):
        messages = [{"role": "user", "content": prompt + note}]
        if a.prefill:
            messages.append({"role": "assistant", "content": a.prefill})
        try:
            reply = http(a.model_url + "/chat/completions", {
                "model": a.model, "messages": messages, "temperature": 0.8, "max_tokens": a.max_tokens,
            }, a.key, timeout=900)
            answers = read_answers(reply["choices"][0]["message"].get("content") or "")
        except (OSError, ValueError, KeyError, IndexError) as e:
            problem = f"{type(e).__name__}: {e}"
        else:
            poor = weak(answers)
            if poor and attempt < 2:
                note = f"\n\nYour last reply could not be used: {poor}. Answer every question again, as valid JSON in the format above."
                continue
            result = vitapia(a.run_url, token, {"responses": [{"person": person["person"], "answers": answers}]})
            if not result["rejected"]:
                return "weak" if poor else None
            problem = "; ".join(result["rejected"][0]["problems"])
            if "Already answered" in problem:
                return None
        note = (f"\n\nYour last reply could not be used: {problem}. Answer every question again, as valid JSON in the "
                "format above, copying the option text exactly.")
    return problem


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true", help="list the model servers and models this computer can reach, then stop")
    p.add_argument("--run-url")
    p.add_argument("--model-url", help="address ending in /v1; found automatically if left out")
    p.add_argument("--model", help="model name as --check shows it")
    p.add_argument("--workers", type=int, default=2, help="people answered at the same time (default 2)")
    p.add_argument("--max-tokens", type=int, default=6000, help="longest reply, including reasoning")
    p.add_argument("--prefill", default="", help='start of every reply; "<think></think>" makes some models skip reasoning')
    p.add_argument("--finish", action="store_true", help="close the run at the end even if some people have no valid answer")
    a = p.parse_args()
    a.key = os.environ.get("LOCAL_MODEL_KEY")

    servers = find_servers([a.model_url.rstrip("/")] if a.model_url else SERVERS, a.key)
    if not servers:
        sys.exit(f"No model server answers at {a.model_url or ', '.join(SERVERS)}. Start one (LM Studio: Developer, Start server; "
                 "Ollama: ollama serve) on this computer, or pass --model-url.")
    if a.check:
        for url, names in servers.items():
            print(url, ", ".join(names) or "(no model loaded)", sep="\n  ")
        return
    token = os.environ.get("VITAPIA_RUN_TOKEN")
    if not (a.run_url and a.model and token):
        p.error("--run-url, --model and the VITAPIA_RUN_TOKEN environment variable are needed")
    a.model_url = next((u for u, names in servers.items() if a.model in names), None)
    if not a.model_url:
        sys.exit(f"Model {a.model!r} was not found. Available: {servers}")

    start, step, first, total, failed, poor = time.time(), 10, 1, 1, {}, []
    with ThreadPoolExecutor(max(1, a.workers)) as pool:
        while first <= total:
            batch = vitapia(f"{a.run_url}?from={first}&limit={step}", token)
            if batch["status"] != "Running":
                break
            total, people = batch["total"], batch["people"]
            for person, problem in zip(people, pool.map(lambda x: answer(x, batch["survey_prompt"], a, token), people)):
                if problem == "weak":
                    poor.append(person["person"])
                elif problem:
                    failed[person["person"]] = problem
            first += step
            print(f"{min(first - 1, total)} of {total} people done, {len(failed)} without a valid answer, {time.time() - start:.0f}s", flush=True)

    for person, problem in failed.items():
        print(f"Person {person}: {problem}"[:300])
    if poor:
        print(f"Kept, but with blank, repeated or wrong-language reasons after 3 tries: {len(poor)} people. Do not quote them; "
              "if it is many, use a larger model.")
    end = vitapia(a.run_url, token, {"responses": [], "finish": True}) if failed and a.finish else vitapia(a.run_url, token)
    print(f"{end['answered']} of {end['total']} answered. Status: {end['status']}.")
    if end["status"] == "Running":
        print("Run the same command again to retry the rest, or add --finish to close the run without them.")


if __name__ == "__main__":
    main()
