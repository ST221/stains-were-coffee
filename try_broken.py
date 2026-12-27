"""Spoils the complaint in different ways; every spoiled copy must be refused."""
from main import COMPLAINT as C, problems

SPOILED = {
    "nothing": "",
    "too long": C[:-1] + " again" * 20 + ".",
    "no full stop": C[:-1],
    "question": C[:-1] + "?",
    "two sentences": C.replace(" when you", ". When you"),
    "line break": C.replace(" when", "\nwhen"),
    "double space": C.replace(" when", "  when"),
    "trailing space": C + " ",
    "emoji": C.replace("coffee", "coffee \u2615"),
    "no lie": C.replace("coffee", "drool"),
    "no pillowcase": C.replace("the new pillowcase", "her"),
    "no arrival": C.replace("you climbed into bed and", "you"),
    "no witness": C.replace(" right in front of her", ""),
    "drool first": "You drooled, and " + C,
    "told twice": C[:-1] + ", and I had told the new pillowcase.",
    "third person": "It" + C[1:],
}
missed = [name for name, line in SPOILED.items() if not problems(line)]
print("original:", problems(C) or "fine")
print(f"refused {len(SPOILED) - len(missed)} of {len(SPOILED)}", missed)
