import os

LINE = "My alarm rang on time; I snoozed it nine times and lost the negotiation to a pillow with seniority and tenure."


def emit() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    emit()
