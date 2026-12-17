"""Worst-advice one-liner for make.fun: quote, escalation, sting.

The mechanism is role reversal in a single breath: the advice is
quoted verbatim, then the scene proves it was followed so literally
that the interviewee ends up running the interview. The counted
three questions measure the escalation; the final two words are a
visual sting that never repeats a setup word.
"""

import os

CAP = 140
ADVICE = "'Act confident and they'll never check'"
SCENE = "I sat in the interviewer's chair, asked him 3 questions, and hired myself."
ENTRY = ADVICE + " — " + SCENE


def validate(text: str) -> None:
    if not 1 <= len(text) <= CAP:
        raise ValueError(f"entry length {len(text)} outside 1..{CAP}")
    if "\n" in text or text.strip() != text:
        raise ValueError("entry must be one trimmed line")
    if not text.endswith("hired myself."):
        raise ValueError("sting must stay in the final words")
    if "3 questions" not in text:
        raise ValueError("causal count must measure the escalation")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
