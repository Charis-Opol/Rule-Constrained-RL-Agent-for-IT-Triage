"""Pre-flight check before the live demo: run it at home, not in front of the examiner.

    .venv\\Scripts\\python -m tools.preflight_demo        (run_live_demo.bat calls it first)

Checks the trained agent loads, runs one fresh hidden-fault incident end to end with the offline
keyword reader, and checks the free local model (Ollama). If Ollama is up it loads the model into
memory, so the first call during the demo is not the slow one. Prints plain OK / PROBLEM lines.
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def line(ok, text):
    print(f"  [{'OK' if ok else 'PROBLEM'}] {text}")
    return ok


def main():
    print("Pre-flight check for the live demo")
    from src.agents.dqn import MaskedDQN
    from src.prototype import live
    from src.prototype.cli import load_inputs, make_reader
    from src.prototype.delegate import make_delegate
    from src.prototype.local_llm import LocalLLM, status
    from src.prototype.triage import run_settings

    core = True
    try:
        model, config, _ = load_inputs()
        run = config["agent_run"]
        model, config, scenario = load_inputs(settings_path=str(run_settings(ROOT / run, ROOT / config["settings"])))
        agent = MaskedDQN.load(str(ROOT / run / "final.zip"), device="cpu")
        line(True, f"Agent loaded: {Path(run).name}")
        t0 = time.perf_counter()
        incident = live.draw(model, scenario, 2026)
        _, report = live.run(incident, make_reader("keyword", model, config), scenario, model, agent, config,
                             delegate=make_delegate("pattern", config), staging=False)
        line(True, f"One live incident ran end to end in {time.perf_counter() - t0:.1f} s "
                   f"({live.outcome(report, incident)}, {report['decision']['checks_run']} checks)")
    except Exception as error:                       # report, do not crash: the presenter needs a plain answer
        core = line(False, f"Agent or pipeline: {type(error).__name__}: {error}")

    ok, msg = status()
    if line(ok, f"Local language model: {msg}"):
        try:
            t0 = time.perf_counter()
            llm = LocalLLM(timeout=180)
            llm.chat("Answer in JSON.", 'Reply with {"ok": true}.',
                     {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]})
            line(True, f"Model loaded into memory ({time.perf_counter() - t0:.0f} s)")
        except Exception as error:
            line(False, f"Model did not answer: {type(error).__name__}: {error}")
    if not ok:
        print("  The demo still works: use the 'keyword' reader and the 'pattern' delegate.")
    print("Ready." if core else "NOT READY: the core pipeline failed (see above).")
    return 0 if core else 1


if __name__ == "__main__":
    sys.exit(main())
