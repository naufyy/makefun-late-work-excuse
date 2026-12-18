import os

ENTRY = (
    "SnoozeProof turns a failed 7:40 alarm into a calm, credible message to "
    "your boss before panic writes it for you. Tell it when you woke, how far away you "
    "are and who is waiting, and it drafts three excuses ranked by "
    "believability, each with an arrival time you can actually keep. One tap "
    "copies the winner into Messages or Slack. Download SnoozeProof tonight "
    "and let tomorrow's worst minute sound planned."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
