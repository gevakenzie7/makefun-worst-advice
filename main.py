"""One Line: The Worst Advice You Ever Actually Followed ($2/1, make.fun).

Recall (type 8 one-liner, playbook section 41/49): a causal number that
measures the confession and a concrete visual sting in the final words,
never repeating the setup word; short wins. The advice is quoted first,
then one escalating scene proves it was followed.
"""
import os

ENTRY = (
    "'Act confident and they'll never check' — I sat in the "
    "interviewer's chair, asked him 3 questions, and hired myself."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
