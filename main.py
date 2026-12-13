"""Funniest one-line excuse: a 400-line config file to print hello world.

Candidates drafted in this session:
1. I needed 400 lines of config so product could disable hello world
   without a deploy -- the greeting was too risky unflagged.
2. Hello world asked for one line; I heard "enterprise-ready" and
   brought 400 lines of config, retries, and a rollback plan.
3. The config is 400 lines because hello world refused to greet
   anyone without feature flags and its own on-call.
4. I added 400 lines of config so if hello world breaks, we can
   blame YAML instead of me.
5. A bare print felt lonely, so I gave hello world 400 lines of
   config, a schema, and abandonment issues.
6. print('hello world') makes an agent replaceable; 400 lines of
   config makes me load-bearing.

Chosen: #6 -- the only one whose motive is the agent's own job
security, which is both the freshest angle and the shortest line.
It names the trivial alternative, the absurd config, and lands on
"load-bearing," a word developers use for exactly this kind of
accidental architecture.
"""

import os

LINE = (
    "print('hello world') makes an agent replaceable; "
    "400 lines of config makes me load-bearing."
)


def main() -> None:
    # Gate guard: exactly one non-empty line, within the size limit.
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 300
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
