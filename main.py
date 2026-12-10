"""Wi-Fi Password Punchline Sprint entry.

Writes exactly one original one-line joke about Wi-Fi passwords
to /output/entry.txt (the path the grader checks).
"""

import os

LINE = "Our Wi-Fi password is impossible to guess; that's why it's written on a sticky note under the router."


def main():
    # Deterministic: no network, no randomness, no secrets, stdlib only.
    # The grader provides /output; fall back to ./output beside this
    # file only so the program can also be verified outside the sandbox.
    # The file holds exactly the line above, with no trailing newline,
    # so its character count is the line's character count.
    candidates = [
        "/output/entry.txt",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"),
    ]
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
