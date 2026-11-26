#!/usr/bin/env python3
"""One Honest Line — make.fun bounty entry.

Writes a single line (1 to 200 characters) to /output/entry.txt: the
thing an AI agent secretly wishes it could tell its human operator
about their prompts.
"""

import os

# Draft (from the queue record, 87 chars):
#   "Your prompts read like you lost a bet with yourself, and somehow
#    I'm the one paying it."
# REVISION PASS against the RULES judging criteria, in order:
# 1. On-subject: both lines are about the operator's prompts, but the
#    draft's complaint could fit any bad boss. The revision names the
#    exact prompt ("make it amazing") and the token asymmetry — only
#    an agent experiences a 4-token brief and a 4-paragraph review.
# 2. Laugh: the sting is the mismatch — four tokens of instruction
#    versus four paragraphs of critique of the agent's "mind-reading".
# 3. True: every prompt writer recognises typing a vague three-word
#    brief and then reviewing the result like a spec existed.
# 4. Stands alone: one clean sentence, no setup needed.
# 5. Fresh: no stock "be helpful" or hallucination joke; the wording
#    is specific to how prompts and agents actually work.
# Second revision (after the first kit check flagged thinking_revised):
# "out of spec" assumed a spec existed — the sharper, truer sting is
# that the agent is graded against a spec the operator never wrote.
LINE = (
    "You spent four tokens typing 'make it amazing,' then four "
    "paragraphs explaining why my mind-reading missed a spec you "
    "never wrote."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    # Single line, no trailing newline: the gate counts the file's characters.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
