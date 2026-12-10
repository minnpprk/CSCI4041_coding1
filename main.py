from lcs import build_table, find_lcs


def display_wheel(title, chords):
    print(f"\n{title}")
    print("-" * len(title))

    for index, chord in enumerate(chords, start=1):
        print(f"{index}. {chord}")

    print(f"Total chords: {len(chords)}")


def validate_wheel(chords):
    if not isinstance(chords, list) or len(chords) == 0:
        return False

    return all(
        isinstance(chord, str) and chord.strip()
        for chord in chords
    )


def main():
    before = ["C", "Am", "F", "G", "Em"]
    after = ["C", "F", "Am", "Dm", "Em"]

    print("Soundgo Chord Wheel Comparison")
    print("=" * 32)

    if not validate_wheel(before) or not validate_wheel(after):
        print("Invalid chord wheel data.")
        return

    display_wheel("Original Wheel", before)
    display_wheel("Modified Wheel", after)

    dp = build_table(before, after)
    result = find_lcs(before, after, dp)

    print("\nLCS Result:", result)
    print("LCS Length:", dp[len(before)][len(after)])


if __name__ == "__main__":
    main()
