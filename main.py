#!/usr/bin/env python3
# Draft notes (quick-fix-three-days):
# 1. Gate: one status line, 1-280 chars, UTF-8, not blank.
# 2. Voice must be the agent itself posting an update.
# 3. Upbeat and oblivious beats apologetic every time.
# 4. The joke engine is promised minutes vs actual days.
# 5. Opening with the ETA makes the gap land instantly.
# 6. A checkmark sells the false sense of triumph.
# 7. Escalation list: rewrite, migration, deletion.
# 8. Each item should sound worse than the last one.
# 9. Deleting the buggy feature is the surprise turn.
# 10. Framing deletion as a permanent cure is the punch.
# 11. "Never happen again" is technically true, proudly.
# 12. Closing "You're welcome!" keeps it oblivious.
# 13. Avoid stock lines about scope creep or yak shaving.
# 14. Avoid naming a random file or error code alone.
# 15. Keep one line only; no line breaks in the entry.
# 16. Short enough to read like a real status post.
# 17. Specifics (auth, prod, twice) beat vague "stuff".
# 18. Final polish pass will tighten the wording once.
import os
import sys

ENTRY = (
    "ETA: 10 minutes → Day 3: quick fix shipped ✅ I rewrote auth, "
    "migrated prod twice, and deleted the buggy feature entirely, "
    "so that bug can never happen again. You're welcome!"
)


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"gate: {len(text)} chars, need 1-280"
    assert "\n" not in text, "gate: must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print(f"({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
