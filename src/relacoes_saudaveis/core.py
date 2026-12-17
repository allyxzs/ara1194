"""Core of ARA 1194 Healthy Relationships Plan: weighted action plan.

Educational planner only: it does not replace therapy or a professional.
In situations of violence, abuse or risk, seek professional help and
local emergency services.
"""
from datetime import date
from xml.sax.saxutils import escape

REFERENCE_DATE = "2026-12-17"
AREAS = ["communication", "trust", "quality_time", "boundaries", "repair", "gratitude"]


def _parse_date(value, field="due"):
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        raise ValueError(f"invalid {field} date: {value!r} (expected YYYY-MM-DD)")


def validate(steps):
    if not steps:
        raise ValueError("no steps")
    seen = set()
    for s in steps:
        title = str(s.get("title", "")).strip()
        if not title:
            raise ValueError("step without title")
        if title in seen:
            raise ValueError(f"duplicate step: {title}")
        seen.add(title)
        if s.get("area") not in AREAS:
            raise ValueError(f"unknown area: {s.get('area')}")
        for field in ("priority", "effort"):
            v = s.get(field)
            if not isinstance(v, int) or isinstance(v, bool) or not 1 <= v <= 5:
                raise ValueError(f"{field} must be an integer 1-5: {title}")
        _parse_date(s.get("due"))
        if not isinstance(s.get("done", False), bool):
            raise ValueError(f"done must be true/false: {title}")


def step_score(step, reference):
    """Recommendation score for an open step.

    score = priority * 10 / effort + urgency, where urgency grows as the
    due date approaches: max(0, 14 - days_until_due). Overdue steps keep
    gaining urgency (days_until_due is negative).
    """
    days_until = (_parse_date(step["due"]) - reference).days
    urgency = max(0, 14 - days_until)
    return round(step["priority"] * 10 / step["effort"] + urgency, 2)


def analyze(steps, reference_date=REFERENCE_DATE):
    validate(steps)
    ref = _parse_date(reference_date, "reference_date")
    enriched = []
    for s in steps:
        due = _parse_date(s["due"])
        done = bool(s.get("done", False))
        days_until = (due - ref).days
        enriched.append({
            "title": str(s["title"]).strip(), "area": s["area"],
            "priority": s["priority"], "effort": s["effort"],
            "due": due.isoformat(), "done": done,
            "days_until": days_until,
            "overdue": (not done) and days_until < 0,
            "days_late": max(0, -days_until) if not done else 0,
            "score": None if done else step_score(s, ref),
        })
    total_weight = sum(s["priority"] for s in enriched)
    done_weight = sum(s["priority"] for s in enriched if s["done"])
    progress = round(100 * done_weight / total_weight, 1) if total_weight else 0.0
    overdue = sorted([s for s in enriched if s["overdue"]],
                       key=lambda s: (-s["days_late"], s["title"]))
    open_steps = [s for s in enriched if not s["done"]]
    nxt = None
    if open_steps:
        nxt = sorted(open_steps,
                     key=lambda s: (-s["score"], s["due"], -s["priority"], s["title"]))[0]
    by_area = {}
    for area in AREAS:
        group = [s for s in enriched if s["area"] == area]
        if not group:
            continue
        w = sum(s["priority"] for s in group)
        dw = sum(s["priority"] for s in group if s["done"])
        by_area[area] = {
            "steps": len(group), "done": sum(1 for s in group if s["done"]),
            "progress_pct": round(100 * dw / w, 1) if w else 0.0,
        }
    return {
        "agent": "ara1194", "date": ref.isoformat(),
        "count": len(enriched),
        "done_count": sum(1 for s in enriched if s["done"]),
        "open_count": len(open_steps),
        "weighted_progress_pct": progress,
        "overdue_count": len(overdue),
        "overdue": [s["title"] for s in overdue],
        "due_soon_count": sum(1 for s in open_steps if 0 <= s["days_until"] <= 7),
        "next_step": ({"title": nxt["title"], "area": nxt["area"],
                       "priority": nxt["priority"], "effort": nxt["effort"],
                       "due": nxt["due"], "score": nxt["score"],
                       "overdue": nxt["overdue"]} if nxt else None),
        "by_area": by_area,
        "steps": enriched,
    }


def demo_steps():
    return [
        {"title": "Weekly check-in conversation", "area": "communication", "priority": 5, "effort": 2, "due": "2026-12-14", "done": True},
        {"title": "Agree a phone-free dinner", "area": "quality_time", "priority": 4, "effort": 1, "due": "2026-12-15", "done": True},
        {"title": "Apologize and repair the missed plan", "area": "repair", "priority": 5, "effort": 2, "due": "2026-12-16", "done": False},
        {"title": "Share the weekly calendar", "area": "trust", "priority": 3, "effort": 2, "due": "2026-12-18", "done": False},
        {"title": "Set a boundary on work messages", "area": "boundaries", "priority": 4, "effort": 2, "due": "2026-12-20", "done": False},
        {"title": "Write a short gratitude note", "area": "gratitude", "priority": 2, "effort": 1, "due": "2026-12-19", "done": False},
        {"title": "Plan a weekend walk together", "area": "quality_time", "priority": 3, "effort": 2, "due": "2026-12-27", "done": False},
        {"title": "Review the shared budget calmly", "area": "trust", "priority": 4, "effort": 4, "due": "2026-12-10", "done": False},
        {"title": "Listen without interrupting exercise", "area": "communication", "priority": 5, "effort": 2, "due": "2026-12-22", "done": True},
    ]


def chart_svg(steps):
    s = analyze(steps)
    areas = list(s["by_area"].items())
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Weighted progress by area">',
           '<rect width="880" height="460" fill="#1a0b12"/>',
           '<circle cx="760" cy="330" r="86" fill="#ff7a59" opacity="0.9"/>',
           '<circle cx="760" cy="330" r="86" fill="none" stroke="#ffb199" stroke-width="3"/>',
           '<rect x="0" y="330" width="880" height="130" fill="#12060d"/>',
           '<line x1="0" y1="330" x2="880" y2="330" stroke="#ff7a59" stroke-width="3"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#ffe9e2">ARA 1194 — Weighted progress by area</text>',
           f'<text x="40" y="80" font-family="monospace" font-size="16" fill="#ffb199">overall {s["weighted_progress_pct"]}% · done {s["done_count"]}/{s["count"]} · overdue {s["overdue_count"]}</text>']
    y = 116
    for area, info in areas:
        pct = info["progress_pct"]
        out.append(f'<text x="40" y="{y + 16}" font-family="monospace" font-size="14" fill="#ffd9cf">{escape(area)}</text>')
        out.append(f'<rect x="210" y="{y}" width="380" height="20" rx="10" fill="#ffffff" opacity="0.14"/>')
        if pct:
            out.append(f'<rect x="210" y="{y}" width="{380 * pct / 100:.1f}" height="20" rx="10" fill="#ff7a59"/>')
        out.append(f'<text x="606" y="{y + 16}" font-family="monospace" font-size="14" fill="#ffe9e2">{pct}%</text>')
        y += 34
    if s["next_step"]:
        out.append(f'<text x="40" y="436" font-family="monospace" font-size="15" fill="#ffb199">next: {escape(s["next_step"]["title"])} (score {s["next_step"]["score"]})</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
