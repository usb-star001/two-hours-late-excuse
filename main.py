"""Two Hours Late, One Perfect Excuse - writes one boss text to /output/entry.txt.

Line design (winner-calibrated): boss-addressed oversleep text, exact times
(6:40 alarm, woke 8:52 = 2h12 late), concrete physical chain (alarm becomes
a dream fire drill, evacuation to the couch), final-clause twist
("stayed evacuated"). 24 words, under the 25-word brief.
"""
import os

LINE = "Sorry boss, running late: my 6:40 alarm became a fire drill in my dream, I evacuated to the couch, and stayed evacuated until 8:52."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
