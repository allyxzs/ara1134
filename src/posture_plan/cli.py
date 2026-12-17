import argparse, json, sys
from .core import build_plan, chart_svg, demo_input, demo_plan
from .server import serve

TEXT = {
    "en": {"title": "ARA 1134 — Posture Plan (demo, 2026-12-17)",
           "week": "Week", "session": "min/session", "total": "min/week",
           "status": "status", "cap": "max increase/week",
           "see": "HOLD: do not progress — see a health professional first.",
           "stop": "Stop if it hurts. Not a prescription; does not replace a health professional."},
    "pt": {"title": "ARA 1134 — Plano de Postura (demo, 2026-12-17)",
           "week": "Semana", "session": "min/sessão", "total": "min/semana",
           "status": "estado", "cap": "aumento máx./semana",
           "see": "PAUSA: não progredir — procure um profissional de saúde antes.",
           "stop": "Pare se doer. Não é prescrição; não substitui profissional de saúde."},
    "es": {"title": "ARA 1134 — Plan de Postura (demo, 2026-12-17)",
           "week": "Semana", "session": "min/sesión", "total": "min/semana",
           "status": "estado", "cap": "aumento máx./semana",
           "see": "PAUSA: no progresar — consulta a un profesional de salud antes.",
           "stop": "Detente si duele. No es prescripción; no sustituye a un profesional de salud."},
}


def show(plan, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for w in plan["weeks"]:
        print(f"- {t['week']} {w['week']}: {w['minutes_per_session']:g} {t['session']} "
              f"x{w['sessions']} = {w['weekly_total_minutes']:g} {t['total']}  "
              f"[{', '.join(w['exercises'])}]")
    print(f"{t['status']}: {plan['status']} · {t['cap']}: "
          f"{plan['max_weekly_increase_pct']}% · total {plan['total_plan_minutes']:g} min")
    if plan["status"] == "hold":
        print(t["see"])
    print(t["stop"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1134 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1134")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(demo_plan(), a.lang)
        return 0
    if a.cmd == "plan":
        if not a.arg:
            print("usage: ara1134 plan exemplo/plano.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(build_plan(data), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_input()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
