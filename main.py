from pathlib import Path

ALARM_SAYS = (
    "I rang at 7:00, you slapped me into the laundry at 7:01, and "
    "after nine snoozes from inside a sock I decided we were both "
    "retired, effective immediately."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ALARM_SAYS, encoding="utf-8")


if __name__ == "__main__":
    main()
