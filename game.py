#!/usr/bin/env python3
"""THE STORY — an ASCII journey through the Bible, Genesis to Revelation."""
import sys
import os

# ---------- ANSI ----------
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"
GOLD = "\033[93m"
GREY = "\033[90m"

COLOR = sys.stdout.isatty()

def c(text, *codes):
    if not COLOR:
        return text
    return "".join(codes) + text + RESET

def slow(text="", delay=0.0):
    print(text)
    if delay and COLOR:
        try:
            import time; time.sleep(delay)
        except Exception:
            pass

def hr(ch="─", n=64):
    return c(ch * n, DIM)

def center(block):
    lines = block.split("\n")
    w = max(len(l) for l in lines)
    pad = max(0, (64 - w) // 2)
    return "\n".join(" " * pad + l for l in lines)

def ask(prompt, options):
    """options: list of (key, label). Returns chosen key."""
    while True:
        print()
        print(c(prompt, BOLD))
        for key, label in options:
            print(f"  {c(key, GOLD)}) {label}")
        try:
            raw = input(c("> choose: ", CYAN)).strip().lower()
        except EOFError:
            return options[0][0]
        for key, _ in options:
            if raw == key.lower():
                return key
        print(c("  (please enter one of the listed letters)", RED))

TITLE = r"""
 ████████╗██╗  ██╗███████╗    ███████╗████████╗ ██████╗ ██████╗ ██╗   ██╗
 ╚══██╔══╝██║  ██║██╔════╝    ██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗╚██╗ ██╔╝
    ██║   ███████║███████╗    ███████╗   ██║   ██║   ██║██████╔╝ ╚████╔╝
    ██║   ██╔══██║╚════██║    ╚════██║   ██║   ██║   ██║██╔══██╗  ╚██╔╝
    ██║   ██║  ██║███████║    ███████║   ██║   ╚██████╔╝██║  ██║   ██║
    ╚═╝   ╚═╝  ╚═╝╚══════╝    ╚══════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝   ╚═╝
           ✦   f r o m   G e n e s i s   t o   R e v e l a t i o n   ✦
"""

ART = {}

ART["creation"] = """
                      .  *  .      ☀
          *   .        \\ | /     .
       .    ______   ――― ○ ―――    ______   .
             \\____/       /|\\      \\____/
        ~   ,-.      🌍         ,-.    ~
       ~~~ ( sea )~~‾‾‾‾|‾‾‾‾( land )~~~^~~~
        ~   `-'    ~    |    ~  `-'   ^
      ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾
"""

ART["fall"] = """
              ,     :
          ___/~\\___ ' `
         /  TREE  \\`. |
        |  of Life | \\|
        |__________|  *
              |
         (\\_/) |
          \\v / *
        ~( )( )~        🍎  ...taken.
          '' ''
"""

ART["flood"] = """
                     __.--.__
                   .'  ||||  '.        ~ ~
        _________ /____||||____\\______
     ~~~ \\  o  o  o  o  o  o  o  o  / ~~
      ~~  '------------------------'  ~
   ~~/~~\\~~~~~~~~~~~~~~~~~~~~~~/~~\\~~~~~
     ~~    ~~~    rain...    ~~~    ~~
"""

ART["exodus"] = """
                  🔥
                 \\ | /
              ┌──―─●─―──┐
              │  BURNING│
              │   BUSH  │
              └─────────┘
        Moses bowed. Sandals off — holy ground.
"""

ART["prophets"] = """
         ⚡  "The word of the LORD came..."  ⚡
            Isaiah · Jeremiah · Ezekiel
              Daniel · Hosea · Malachi
                    \\  |  /
                  ――― ● ―――
                    /  |  \\
               (a voice crying in the wilderness)
"""

ART["nativity"] = """
            ★
           /|\\        ✧
          / ★ \\
         /_____\\
        |  _ _  |
        | (o_o) |   👶  — wrapped in swaddling cloths
        |  †††  |      lying in a manger
        |_______|
       /  stable  \\
"""

ART["crucifixion"] = """
              _______________
             |  INRI         |
             |               |
        ═════╪═══════        |
             ║               |
             ║               |
             ║               |
        ~ darkness over the land ~
         "Father, forgive them..."
"""

ART["resurrection"] = """
            \\   |   /
          ─── ● ✦ ● ───      He is not here;
            /   |   \\        He is RISEN!
         ✦  ¯¯\\_|_/¯¯  ✦
        ( light breaks the tomb )
             ALLELUIA
"""

CHAPTERS = [
    dict(
        name="Genesis 1–2 · The Creation",
        color=GREEN,
        art="creation",
        intro=("In the beginning, God created the heavens and the earth.\n"
               "Light split from dark, waters from land, and at last —\n"
               "humankind, made in the image of God, given a garden."),
        prompt="The garden stretches before you. What do you do first?",
        choices=[
            ("a", "Tend and keep the garden (steward it well)",
             "You named the animals and walked with God in the cool of the day. +10", 10),
            ("b", "Wander off alone to explore the far trees",
             "You saw wonders, but missed the evening walk with God. +4", 4),
            ("c", "Count the stars and marvel",
             "You pondered the vastness — awe is the beginning of wisdom. +7", 7),
        ],
        outro="And God saw everything that he had made, and behold, it was very good.",
    ),
    dict(
        name="Genesis 3 · The Fall",
        color=YELLOW,
        art="fall",
        intro=("A serpent, more cunning than any beast, whispers:\n"
               "'Did God really say...?'" ),
        prompt="The fruit glitters on the bough. What do you do?",
        choices=[
            ("a", "Refuse, and cling to God's word",
             "You trusted and obeyed; the serpent hissed away hungry. +12", 12),
            ("b", "Hesitate — look longingly but walk away",
             "Temptation resisted narrowly. The garden feels heavier now. +6", 6),
            ("c", "Take and eat",
             "The eyes open; shame arrives; Eden's gate closes behind cherubim. +1", 1),
        ],
        outro="Yet a promise was planted even here: her offspring will crush the serpent's head.",
    ),
    dict(
        name="Genesis 6–9 · The Flood",
        color=CYAN,
        art="flood",
        intro=("Wickedness covers the earth, but Noah finds grace.\n"
               "Rain for forty days. An ark of gopher wood. A door left open."),
        prompt="The rain begins. You are aboard the ark. What now?",
        choices=[
            ("a", "Care for the animals day and night",
             "Every creature kept alive through the deep. +10", 10),
            ("b", "Send out the raven, then the dove, watching for land",
             "An olive leaf! Dry ground appears. +8", 8),
            ("c", "Stand at the rail and mourn the drowned world",
             "Grief is honest too; the waters remember. +5", 5),
        ],
        outro="God set a bow in the clouds — a covenant that flood shall never again destroy all flesh.",
    ),
    dict(
        name="Exodus · Deliverance",
        color=MAGENTA,
        art="exodus",
        intro=("Israel groans under Pharaoh's bricks.\n"
               "A fugitive shepherd stands before a bush that burns, yet is not consumed."),
        prompt="At the Red Sea, walls of water part before you. What do you do?",
        choices=[
            ("a", "Walk through between the walls of water, trusting",
             "On dry ground through the sea; the chariots stall behind. +12", 12),
            ("b", "Follow slowly, looking back at the waves",
             "You crossed, though fear rode your shoulder the whole way. +6", 6),
            ("c", "Complain that Egypt's leeks were better than freedom",
             "Manna falls anyway; grace outlasts grumbling. +3", 3),
        ],
        outro="Then Miriam took a timbrel: 'Sing to the LORD, for he has triumphed gloriously!'",
    ),
    dict(
        name="Kings & Prophets · The Word",
        color=GOLD,
        art="prophets",
        intro=("Kingdoms rise and fall. David sings; Solomon builds;\n"
               "and prophets thunder mercy and justice into deaf ears."),
        prompt="You hear Elijah on Carmel against four hundred prophets of Baal. Stand where?",
        choices=[
            ("a", "Beside Elijah on the altar's ridge",
             "Fire falls; the people cry 'The LORD, he is God!' +11", 11),
            ("b", "In the crowd, quietly convinced",
             "Conviction kindles in secret — a lamp unlit, waiting. +7", 7),
            ("c", "Far off, mocking both sides",
             "Yet even scoffers live to see quiet mercies. +2", 2),
        ],
        outro="Still the prophets whispered of a Suffering Servant to come.",
    ),
    dict(
        name="Luke 2 · The Nativity",
        color=WHITE,
        art="nativity",
        intro=("Four hundred silent years break with a baby's cry in Bethlehem.\n"
               "Shepherds, angels, a star over a feed-trough."),
        prompt="Angels fill the night sky over the fields. What do you do?",
        choices=[
            ("a", "Run to Bethlehem to see this thing that has happened",
             "'They made known the saying that had been told them concerning this child.' +10", 10),
            ("b", "Stay with the sheep but tell everyone later",
             "Good news delayed is still good news. +7", 7),
            ("c", "Follow the star only as far as curiosity carries",
             "Herod's palace glittered brighter than the manger — wrong door. +3", 3),
        ],
        outro="The Word became flesh and dwelt among us.",
    ),
    dict(
        name="John 19 · The Crucifixion",
        color=RED,
        art="crucifixion",
        intro=("Betrayal by a kiss. A crown woven of thorns.\n"
               "Golgotha, the place of the skull. Darkness at noon."),
        prompt="You stand near the cross. What do you do?",
        choices=[
            ("a", "Stay until the very end, weeping with the women",
             "'Woman, behold your son.' Faithfulness in the darkest hour. +13", 13),
            ("b", "Watch from a distance, afraid but present",
             "Fear kept you far, yet far is still there. +6", 6),
            ("c", "Like the thief, ask: 'Remember me when you come into your kingdom'",
             "'Today you will be with me in paradise.' +14", 14),
        ],
        outro="'It is finished.' The temple curtain tears from top to bottom.",
    ),
    dict(
        name="Matthew 28 · The Resurrection",
        color=CYAN,
        art="resurrection",
        intro=("Early, while it is still dark, women come to the tomb with spices\n"
               "— and find the stone rolled away."),
        prompt="The stone is rolled away. What do you do?",
        choices=[
            ("a", "Believe, and run to tell the others",
             "'He is not here; he has risen!' You become a herald. +15", 15),
            ("b", "Look inside the empty tomb, wondering",
             "'Why do you seek the living among the dead?' Wonder is a start. +9", 9),
            ("c", "Hide behind locked doors like the rest",
             "Even there He comes — 'Peace be with you.' +6", 6),
        ],
        outro="For forty days He teaches, then ascends — and the Spirit falls like fire.",
    ),
]

EPILOGUE_ART = """
        ╔══════════════════════════════════════╗
        ║   REVELATION 21 · ALL THINGS NEW     ║
        ║                                      ║
        ║   'Behold, I am making all things    ║
        ║        new.' — no more death,        ║
        ║   no more sea, no more night.        ║
        ╚══════════════════════════════════════╝
"""


def title_screen():
    print(c(center(TITLE), GOLD, BOLD))
    print(hr())
    print(c("  An interactive journey through Scripture — eight chapters,", GREY))
    print(c("  from the garden of Eden to the New Jerusalem.", GREY))
    print(hr())


def main():
    score = 0
    log = []
    title_screen()
    choice = ask("Press [s] to begin, or [q] to quit.", [("s", "Begin the story"), ("q", "Quit")])
    if choice == "q":
        slow("Farewell, traveler.")
        return

    for i, ch in enumerate(CHAPTERS):
        col = ch["color"]
        print()
        print(hr("="))
        print(c(f"  CHAPTER {i+1} OF {len(CHAPTERS)} — {ch['name']}", BOLD, col))
        print(hr("="))
        art = ART[ch["art"]]
        # per-line colorize art
        for line in art.strip("\n").split("\n"):
            print(c(line, col))
        slow()
        print(c(ch["intro"], WHITE))
        pick = ask(ch["prompt"], [(k, lab) for k, lab, _, _ in ch["choices"]])
        for k, label, result, pts in ch["choices"]:
            if k == pick:
                print()
                print(c("» " + label, DIM))
                print(c(result, GREEN if pts >= 8 else YELLOW))
                score += pts
                log.append((ch["name"], label, pts))
        print()
        print(c("✦ " + ch["outro"], GOLD))

    print()
    print(hr("="))
    for line in EPILOGUE_ART.strip("\n").split("\n"):
        print(c(line, MAGENTA, BOLD))
    print(hr("="))
    slow()
    print(c("  YOUR JOURNEY", BOLD))
    for name, label, pts in log:
        print(f"  • {c(name, DIM)}  →  {label}  {c(f'(+{pts})', GREEN)}")
    rank, rc = ("Saint of the New Jerusalem", GOLD) if score >= 85 else \
               ("Faithful Pilgrim", CYAN) if score >= 60 else \
               ("Earnest Seeker", WHITE) if score >= 40 else \
               ("Wandering Traveler", GREY)
    print()
    print(c(f"  FINAL SCORE: {score} / 100", BOLD, rc))
    print(c(f"  RANK: {rank}", BOLD, rc))
    print(hr())
    print(c("  Thanks for playing THE STORY. ✝", GOLD))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted.")
