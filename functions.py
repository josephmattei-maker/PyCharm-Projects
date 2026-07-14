# ─────────────────────────────────────────────────────────────
# ArachnoPhonics — helper functions
#
# Build these out across L15–L17. The skeletons below are just
# enough to let main.py import them without crashing.
# ─────────────────────────────────────────────────────────────


def load_words(path):
    """Return a list of words read from `path` (one per line)."""
    # TODO (L15): open the file, strip blank lines, return list.
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


def build_display(secret, guessed_letters):
    """Return the word with unguessed letters replaced by '_'."""
    # TODO (L15): show guessed letters, hide the rest behind '_'.
    return " ".join(c if c in guessed_letters else "_" for c in secret)


# TODO (L16): add a function that validates a single-letter guess.
# TODO (L17): add a function that asks the player if they want to play again.
