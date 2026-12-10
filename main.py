from pathlib import Path

REFLECTION = (
    "Dear future me, remember the night you watched a coin you owned fall 80% "
    "while you refreshed the chart like it owed you money? You did not lose "
    "because the market was cruel; you lost because you bought a story you "
    "could not explain to a stranger."
)

RULE_AND_SIGNOFF = (
    "So here is the rule, carved where you cannot trade around it: if you "
    "cannot say in one sentence why you own it, you do not own an investment, "
    "you rent anxiety. Hold cash, sleep, and let the next shiny thing pass "
    "without you. - You, from 2026"
)

ENTRY_TEXT = " ".join((REFLECTION, RULE_AND_SIGNOFF))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
