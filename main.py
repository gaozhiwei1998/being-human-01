"""Entry for make.fun competition u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.

Writes a one-sentence product review of being human, star rating
included, to /output/entry.txt (gate: 180 characters).

Why this line: treating life as a product only works if every
complaint is a feature a reviewer would actually list. Gorgeous
graphics is the honest praise that earns the three stars. No save
points is the oldest grievance there is. An eighteen-year tutorial
lands because everyone remembers being unskippable and small.
The update that removes knees is the closer: ageing described as
a software patch nobody consented to. Three stars is the right
score for something nobody would return but everybody complains
about in the comments.
Would not recommend, would not uninstall either.
"""
import os

LINE = "Three stars: gorgeous graphics, no save points, the tutorial lasts eighteen years, and every update quietly removes a feature I was using, like knees."


def write_entry(line, out_dir):
    """Validate the review and write it to entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("review is empty")
    if len(text) > 180:
        raise ValueError("review is over the 180-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
