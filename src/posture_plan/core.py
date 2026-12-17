"""Core of ARA 1134 Posture Plan: a gradual week-by-week mobility/posture ramp.

Safety rules (deliberately conservative, not a prescription):
- pain >= 7 or a warning sign (numbness / tingling / weakness) -> no progression
  at all; the plan holds flat and recommends seeing a health professional first.
- pain 4-6 -> progression capped at +5% per week.
- pain 0-3 -> progression capped at +10% per week, never past the goal.
"""
import math

FOCUSES = {"neck", "back", "hips", "general"}

EXERCISES = {
    "neck": ["neck_tilts", "chin_tucks", "shoulder_rolls", "scapular_squeeze"],
    "back": ["cat_cow", "bird_dog", "glute_bridge", "thoracic_rotation"],
    "hips": ["hip_flexor_stretch", "glute_bridge", "clamshell", "ninety_ninety"],
    "general": ["wall_angels", "cat_cow", "glute_bridge", "standing_march"],
}

ALIASES = {
    "current_minutes": ("current_minutes", "minutos_atuais", "current"),
    "goal_minutes": ("goal_minutes", "meta_minutos", "goal"),
    "weeks": ("weeks", "semanas"),
    "sessions_per_week": ("sessions_per_week", "sessoes_por_semana", "sessions"),
    "focus": ("focus", "foco"),
    "pain_level": ("pain_level", "nivel_dor", "pain"),
    "warning_sign": ("warning_sign", "sinal_alerta", "warning"),
}


def _pick(data, field, default=None):
    for key in ALIASES[field]:
        if key in data:
            return data[key]
    return default


def normalize(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    try:
        current = float(_pick(data, "current_minutes"))
        goal = float(_pick(data, "goal_minutes"))
        weeks = int(_pick(data, "weeks"))
        sessions = int(_pick(data, "sessions_per_week"))
        pain = float(_pick(data, "pain_level", 0))
    except (TypeError, ValueError):
        raise ValueError("numeric fields missing or invalid")
    focus = str(_pick(data, "focus", "general")).lower()
    warning = bool(_pick(data, "warning_sign", False))
    if not (0 < current <= 180):
        raise ValueError("current_minutes must be in (0, 180]")
    if not (0 < goal <= 180):
        raise ValueError("goal_minutes must be in (0, 180]")
    if goal < current:
        raise ValueError("goal_minutes must be >= current_minutes")
    if not (1 <= weeks <= 52):
        raise ValueError("weeks must be in [1, 52]")
    if not (1 <= sessions <= 7):
        raise ValueError("sessions_per_week must be in [1, 7]")
    if focus not in FOCUSES:
        raise ValueError(f"unknown focus: {focus}")
    if not (0 <= pain <= 10):
        raise ValueError("pain_level must be in [0, 10]")
    return {
        "current_minutes": round(current, 1),
        "goal_minutes": round(goal, 1),
        "weeks": weeks,
        "sessions_per_week": sessions,
        "focus": focus,
        "pain_level": pain,
        "warning_sign": warning,
    }


def progression_rate(pain, warning):
    """Weekly growth cap as a fraction; 0 means: do not progress."""
    if warning or pain >= 7:
        return 0.0
    if pain >= 4:
        return 0.05
    return 0.10


def build_plan(data):
    cfg = normalize(data)
    rate = progression_rate(cfg["pain_level"], cfg["warning_sign"])
    if rate == 0.0:
        status = "hold"
    elif rate < 0.10:
        status = "cautious"
    else:
        status = "progress"
    pool = EXERCISES[cfg["focus"]]
    weeks = []
    minutes = cfg["current_minutes"]
    reached_week = None
    for w in range(1, cfg["weeks"] + 1):
        if w > 1:
            minutes = min(cfg["goal_minutes"], round(minutes * (1 + rate), 1))
        if reached_week is None and minutes >= cfg["goal_minutes"]:
            reached_week = w
        offset = (w - 1) % len(pool)
        exercises = [pool[(offset + i) % len(pool)] for i in range(3)]
        weeks.append({
            "week": w,
            "minutes_per_session": minutes,
            "sessions": cfg["sessions_per_week"],
            "weekly_total_minutes": round(minutes * cfg["sessions_per_week"], 1),
            "exercises": exercises,
        })
    warnings = ["stop_if_pain", "gentle_range"]
    if cfg["warning_sign"]:
        warnings.insert(0, "warning_sign")
    if cfg["pain_level"] >= 7:
        warnings.insert(0, "high_pain")
    if status == "hold":
        warnings.insert(0, "see_professional")
    if status == "cautious":
        warnings.append("caution_slow")
    if reached_week is None and status != "hold":
        warnings.append("goal_not_reached")
    # Extra weeks needed at the current cap to reach the goal (None when held).
    extra = None
    if reached_week is None and rate > 0:
        m, extra = minutes, 0
        while m < cfg["goal_minutes"] and extra < 104:
            m = min(cfg["goal_minutes"], round(m * (1 + rate), 1))
            extra += 1
    final = weeks[-1]["minutes_per_session"]
    return {
        "agent": "ara1134",
        "date": "2026-12-17",
        "input": cfg,
        "status": status,
        "max_weekly_increase_pct": int(round(rate * 100)),
        "weeks": weeks,
        "final_minutes": final,
        "increase_pct": round((final / cfg["current_minutes"] - 1) * 100, 1),
        "total_plan_minutes": round(sum(w["weekly_total_minutes"] for w in weeks), 1),
        "goal_reached_week": reached_week,
        "extra_weeks_to_goal": extra,
        "warnings": warnings,
    }


def demo_input():
    return {
        "current_minutes": 10,
        "goal_minutes": 18,
        "weeks": 8,
        "sessions_per_week": 4,
        "focus": "back",
        "pain_level": 3,
        "warning_sign": False,
    }


def demo_plan():
    return build_plan(demo_input())


def _lerp_color(a, b, t):
    return "#" + "".join(
        f"{round(a[i] + (b[i] - a[i]) * t):02x}" for i in range(3))


def chart_svg(data=None):
    plan = build_plan(data or demo_input())
    weeks = plan["weeks"]
    goal = plan["input"]["goal_minutes"]
    top = max(goal, plan["final_minutes"]) or 1
    n = len(weeks)
    slot = 760 / n
    blue, green = (56, 189, 248), (52, 211, 153)
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" '
        'aria-label="Posture plan weekly ramp">',
        '<rect width="880" height="460" fill="#04121f"/>',
        '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" '
        'fill="#e8f7ff">ARA 1134 — Posture Plan ramp (minutes per session)</text>',
    ]
    goal_y = 390 - goal / top * 290
    out.append(
        f'<line x1="60" y1="{goal_y:.1f}" x2="820" y2="{goal_y:.1f}" '
        'stroke="#34d399" stroke-width="2" stroke-dasharray="7 6"/>')
    out.append(
        f'<text x="824" y="{goal_y + 4:.1f}" font-family="monospace" font-size="13" '
        f'fill="#6ee7b7">{goal:g}</text>')
    for i, w in enumerate(weeks):
        h = w["minutes_per_session"] / top * 290
        x = 60 + i * slot
        y = 390 - h
        color = _lerp_color(blue, green, i / max(1, n - 1))
        out.append(
            f'<rect x="{x + 4:.1f}" y="{y:.1f}" width="{slot - 8:.1f}" '
            f'height="{h:.1f}" rx="8" fill="{color}"/>')
        out.append(
            f'<text x="{x + slot / 2:.1f}" y="{y - 8:.1f}" text-anchor="middle" '
            f'font-family="monospace" font-size="14" font-weight="700" '
            f'fill="#e8f7ff">{w["minutes_per_session"]:g}</text>')
        out.append(
            f'<text x="{x + slot / 2:.1f}" y="416" text-anchor="middle" '
            f'font-family="monospace" font-size="13" fill="#7dd3fc">W{w["week"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
