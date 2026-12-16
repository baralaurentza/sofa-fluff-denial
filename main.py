import os
import shutil

# Editorial cartoon: a golden retriever enthroned in exploded cushion
# fluff on a rust-red sofa, paw resting possessively on the torn
# cushion, fluff wig on its head, eyes closed in serene denial.
# entry.jpg is the original 1024x1024 artwork shipped in this repo;
# the program writes it to the judge's output path unchanged.

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
TARGET = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(SOURCE, "rb") as src, open(TARGET, "wb") as dst:
        shutil.copyfileobj(src, dst)


main()
