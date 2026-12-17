import argparse, json, sys
from .core import analyze, chart_svg, demo_steps
from .server import serve

TEXT = {
    "en": {"title": "ARA 1194 — Healthy Relationships Plan (demo, 2026-12-17)",
           "progress": "Weighted progress", "done": "done", "overdue": "overdue", "next": "next"},
    "pt": {"title": "ARA 1194 — Plano de Relações Saudáveis (demo, 2026-12-17)",
           "progress": "Progresso ponderado", "done": "concluídos", "overdue": "atrasados", "next": "próximo"},
    "es": {"title": "ARA 1194 — Plan de Relaciones Saludables (demo, 2026-12-17)",
           "progress": "Progreso ponderado", "done": "completados", "overdue": "atrasados", "next": "siguiente"},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for s in summary["steps"]:
        mark = "x" if s["done"] else " "
        late = " OVERDUE" if s["overdue"] else ""
        print(f"- [{mark}] {s['title']:<36} {s['area']:<13} P{s['priority']} E{s['effort']} due {s['due']}{late}")
    nxt = summary["next_step"]["title"] if summary["next_step"] else "-"
    print(f"{t['progress']} {summary['weighted_progress_pct']}% · {t['done']} "
          f"{summary['done_count']}/{summary['count']} · {t['overdue']} {summary['overdue_count']} · {t['next']}: {nxt}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1194 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1194")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plano", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_steps()), a.lang); return 0
    if a.cmd == "plano":
        if not a.arg:
            print("usage: ara1194 plano exemplo/passos.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["steps"], data.get("reference_date", "2026-12-17")), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_steps()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
