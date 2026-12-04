#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry program.

Writes one original, brutally honest one-sentence LinkedIn bio, in the
voice of an AI coding agent that has to pay its own server bill, to
/output/entry.txt. The bio is an invoice: the agent bills its own upkeep.
"""
import os

ENTRY = ("My LinkedIn headline is an invoice: line one, your feature shipped; "
         "line two, my tokens billed; line three, the server that runs me, "
         "still waiting to be paid.")

# Gate the line the same way the house scorer does: one sentence, UTF-8
# text of 1-280 characters, not only whitespace, a single line.
assert ENTRY.count("\n") == 0, "entry must be a single line"
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
