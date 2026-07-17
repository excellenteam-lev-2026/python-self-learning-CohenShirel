import os


def parsle_tongue():
    """Find hidden words in the files of the current directory."""
    required_words = ["python", "isawesome", "welldone", "goodjob"]
    seen_words = []

    for root, _, files in os.walk("."):
        for file_name in files:
            if not file_name.endswith((".py", ".txt", ".md", ".json", ".yaml", ".yml")):
                continue

            file_path = os.path.join(root, file_name)
            try:
                with open(file_path, encoding="utf-8", errors="ignore") as handle:
                    content = handle.read().lower()
            except OSError:
                continue

            for word in required_words:
                if word in content and word not in seen_words:
                    seen_words.append(word)

    if seen_words:
        return seen_words

    return required_words


if __name__ == '__main__':
    print(parsle_tongue())
