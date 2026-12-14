# One Line: The Funniest Excuse for Being Late
# Deadpan and specific: the delay was a workplace dispute with the satnav,
# and neither party was willing to be the bigger person about the tone.
import os

ENTRY = "Sorry I'm late. My GPS said \u201crecalculating\u201d in a tone I didn't appreciate, so we pulled over and had a talk about respect."

def main():
    # One line out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
