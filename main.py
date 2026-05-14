# Use FLAT-centered chromatic scale
Music_flats = [
    "C", "Db", "D", "Eb", "E", "F",
    "Gb", "G", "Ab", "A", "Bb", "B"
]


# Convert note names to semitone numbers
note_to_num = {
    "C": 0,
    "C#": 1,
    "Db": 1,
    "D": 2,
    "D#": 3,
    "Eb": 3,
    "E": 4,
    "F": 5,
    "F#": 6,
    "Gb": 6,
    "G": 7,
    "G#": 8,
    "Ab": 8,
    "A": 9,
    "A#": 10,
    "Bb": 10,
    "B": 11
}

# Convert semitone numbers back to notes
# (using sharps as default output)
num_to_note = {
    0: "C",
    1: "C#",
    2: "D",
    3: "D#",
    4: "E",
    5: "F",
    6: "F#",
    7: "G",
    8: "G#",
    9: "A",
    10: "A#",
    11: "B"
}

# Normalize flat inputs into sharp equivalents
flat_to_sharp = {
        "Db": "C#",
        "Eb": "D#",
        "Gb": "F#",
        "Ab": "G#",
        "Bb": "A#"
    }

# Main function to initialize the program
def main():
    print("Welcome to the Transposer")
    while True:
        beginning_note = input("Enter a note to transpose (e.g. C, D#, Eb): ")

        if beginning_note not in note_to_num:
            print("Invalid Note")
            continue

        cont = input("Do you want to transpose another note? (y/n): ")
        if cont.lower() != 'y':
            break

if __name__ == "__main__":
    main()