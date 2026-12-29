"""Prints the script of episode 8 as a recording sheet, with sources and missing recordings."""
from zkmarek.video.slides.e8.narration import NARRATION


def main():
    missing = [line_id for line_id in NARRATION.lines if NARRATION.recording(line_id) is None]
    total = sum(NARRATION.duration(line_id) for line_id in NARRATION.lines)
    print("# Recording sheet\n")
    print(f"{len(NARRATION.lines)} lines, about {total / 60:.0f} minutes, {len(missing)} still to record.")
    print(f"Save each line as `{NARRATION.sound_directory}/<id>.mp3`.\n")
    for line_id, line in NARRATION.lines.items():
        status = "to record" if line_id in missing else "recorded"
        print(f"## {line_id} ({status}, {NARRATION.duration(line_id):.0f} s)\n\n{line.text}\n")
        for source in line.sources:
            print(f"- {source}")
        if line.sources:
            print()


if __name__ == "__main__":
    main()
