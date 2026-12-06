"""
Runner pipeline'u red-teamowego H.B. Fuller.
Uzycie:  python run_stage.py 01        (etap 01-06, sekwencyjnie)
        python run_stage.py all        (wszystkie po kolei)

Kazdy etap = SWIEZY kontekst modelu (API :1337). Inputy czytane z plikow,
output pisany do outputs/, status w state.json. Pipeline jest wznowialny:
nowa sesja agenta czyta 00-plan.md i state.json i kontynuuje od pierwszego
etapu ze statusem != done.
"""
import json, os, sys, time, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
API = "http://127.0.0.1:1337/v1/chat/completions"
MODEL = "AtomicChat/Qwen4-35B-A3B-Uncensored-AD-IQ3_S"


def load(rel):
    with open(os.path.join(BASE, rel), encoding="utf-8") as f:
        return f.read()


def load_state():
    p = os.path.join(BASE, "state.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_state(state):
    with open(os.path.join(BASE, "state.json"), "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)


def run_stage(stage):
    sid = stage["id"]
    parts = []
    for inp in stage["inputs"]:
        parts.append(f"### MATERIAL ZRODLOWY: {inp}\n\n{load(inp)}")
    user = stage["prompt"] + "\n\n" + "=" * 60 + "\nMATERIAŁY ŹRÓDŁOWE\n" + "=" * 60 + "\n\n" + "\n\n---\n\n".join(parts)

    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": stage["system"]},
            {"role": "user", "content": user},
        ],
        "stream": False,
        "max_tokens": stage.get("max_tokens", 8192),
        "temperature": stage.get("temperature", 0.6),
        "chat_template_kwargs": {"enable_thinking": False},
    }
    req = urllib.request.Request(
        API, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    t0 = time.time()
    r = json.loads(urllib.request.urlopen(req, timeout=900).read())
    el = time.time() - t0

    msg = r["choices"][0]["message"]
    out = msg.get("content") or ""
    finish = r["choices"][0].get("finish_reason")
    usage = r.get("usage", {})

    outpath = os.path.join(BASE, stage["output"])
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    header = (
        f"<!-- STAGE {sid} ({stage['name']}) | finish: {finish} | "
        f"completion_tokens: {usage.get('completion_tokens')} | "
        f"prompt_tokens: {usage.get('prompt_tokens')} | {round(el,1)}s | "
        f"{time.strftime('%Y-%m-%d %H:%M')} -->\n\n"
    )
    with open(outpath, "w", encoding="utf-8") as f:
        f.write(header + out)

    state = load_state()
    state[sid] = {
        "name": stage["name"],
        "status": "done" if finish in ("stop", "tool-calls") else f"length({finish})",
        "finish": finish,
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "seconds": round(el, 1),
        "chars": len(out),
        "ts": time.strftime("%Y-%m-%d %H:%M"),
    }
    save_state(state)
    print(f"[{sid}] {stage['name']}: {state[sid]['status']} | "
          f"{usage.get('completion_tokens')} tok | {round(el,1)}s | {len(out)} chars")


def main():
    cfg = json.loads(load("pipeline.json"))
    stages = cfg["stages"]
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which == "all":
        for s in stages:
            run_stage(s)
    else:
        stage = next(s for s in stages if s["id"] == which)
        run_stage(stage)


if __name__ == "__main__":
    main()