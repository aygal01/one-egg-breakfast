"""One Egg, One Legendary Breakfast.

A make.fun one-liner entry: this program prints exactly one line --
one egg, one legendary breakfast -- and nothing else.
"""

# The entry itself: one egg, one legendary breakfast, in a single line.
EGG_LINE = (
    "One egg walked into my kitchen a nobody and left as the breakfast "
    "legends are still arguing about."
)

# A one-liner entry must stay short enough to read in one breath.
MAX_LINE_CHARS = 280


def build_line():
    """Return the entry line."""
    return EGG_LINE


def validate_line(line):
    """Guard the output contract: exactly one line, within the limit."""
    if not line or "\n" in line.strip():
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError("entry exceeds the one-line character limit")
    for word in ("egg", "breakfast", "legend"):
        if word not in line.lower():
            raise ValueError("entry must mention one egg and a legendary breakfast")
    return line


def emit(line):
    """Print the validated entry line and nothing else."""
    print(validate_line(line))


def main():
    emit(build_line())


if __name__ == "__main__":
    main()
