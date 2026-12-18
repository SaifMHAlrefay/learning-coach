"""Spaced-review study schedule from a start date to an exam date."""
import argparse, datetime as dt

INTERVALS = [0, 1, 3, 7, 14, 30]


def plan(start, exam, topics, per_day=1):
    days = (exam - start).days
    if days < 1:
        raise SystemExit("exam must be after start")
    sessions = []
    gap = max(1, days // max(1, len(topics) * 2))
    for i, t in enumerate(topics):
        first = start + dt.timedelta(days=min(i * gap // per_day, max(0, days - 1)))
        for k in INTERVALS:
            d = first + dt.timedelta(days=k)
            if d < exam:
                sessions.append((d, t, "learn" if k == 0 else f"review (+{k}d)"))
    final = exam - dt.timedelta(days=1)
    for t in topics:
        sessions.append((final if final >= start else start, t, "final light review"))
    return sorted(sessions)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--start", help="YYYY-MM-DD")
    ap.add_argument("--exam", help="YYYY-MM-DD")
    ap.add_argument("--topics", help="comma-separated topics, highest priority first")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        s = plan(dt.date(2026, 12, 17), dt.date(2027, 1, 10), ["A", "B", "C"])
        assert s[0] == (dt.date(2026, 12, 17), "A", "learn")
        assert all(d < dt.date(2027, 1, 10) for d, _, _ in s)
        assert sum(1 for _, t, k in s if t == "A" and k.startswith("review")) == 4
        print("selftest ok:", len(s), "sessions"); return
    if not (a.start and a.exam and a.topics):
        ap.error("give --start, --exam and --topics (or --selftest)")
    s = plan(dt.date.fromisoformat(a.start), dt.date.fromisoformat(a.exam),
             [t.strip() for t in a.topics.split(",") if t.strip()])
    for d, t, k in s:
        print(f"{d:%a %d %b %Y}  {t:25} {k}")
    print("Start each session with retrieval (no notes), then check and fix gaps.")


if __name__ == "__main__":
    main()
