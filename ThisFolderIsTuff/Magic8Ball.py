import random as r
import time as t

a1 = [
    "It is certain.",
    "Yes, definitely.",
    "Most likely.",
    "Ask again later.",
    "Concentrate and ask again.",
    "Don't count on it.",
    "My sources say no.",
    "Very doubtful."
]

while True:
    q = input("Ask the Magic 8-Ball a question: ").strip()
    while q == "":
        q = input("Type an actual question. ").strip()

    print("Thinking", end="", flush=True)
    for _ in range(3):
        t.sleep(1)
        print(".", end="", flush=True)
    print()

    print(r.choice(a1))

    while True:
        a = input("Ask another? (Y/N) ").lower().strip()
        if a in ("y","n"):
            break
        print("Type Y or N.")

    if a == "n":
        break