"""Mom Just Learned to Text: The One-Liner.

Candidate lines drafted and sparred against the judge brief
(real mom voice, sharp surprising turn, instantly recognizable,
every word earns its place):

1. "HI HONEY THIS IS MOM. I AM TEXTING NOW. DO NOT REPLY, I DON'T
   KNOW HOW TO READ THEM YET. LOVE, MOM"
   Warm paradox, but the caps-and-sign-off gag is the expected one.
2. "THIS IS MOM. WHY IS EVERYONE YELLING. oh sorry honey that was
   me. sunday dinner?"
   Clever caps turn, lands fast, but it is a joke about typing,
   not a mom doing something specific.
3. "Dear Michael, I hope this text finds you well. Dinner Sunday
   at six. Please confirm receipt. Warmest regards, Mom"
   Email-formality is recognizable; the laugh is mild, not big.
4. "HELLO EVERYONE THIS IS MOM. I MEANT TO TEXT YOUR SISTER. SINCE
   YOU'RE ALL HERE, SUNDAY DINNER. BRING CHAIRS. -MOM"
   Complete group-chat scene, but 113 characters of setup.
5. All-caps eggplant version: the emojis stop popping and the
   warmth of the sign-off gets shouted away.

Winner: the mixed-case eggplant line. A brand-new texter proudly
announcing she found the emojis, innocently triple-texting the one
emoji everyone else reads differently, then landing on Sunday
dinner and signing her name like a letter. Visual surprise,
specific mom detail, warm, and short.
"""

import os

LINE = (
    "Hi honey it's Mom!! I found the emojis "
    "\U0001F346\U0001F346\U0001F346 "
    "Eggplant parmesan Sunday, come hungry. Love, Mom"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
