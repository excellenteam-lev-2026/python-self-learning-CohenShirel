import re


def long_cat_is_long(text):
    """Count the length of each word in the given text."""
    words = re.findall(r"[A-Za-z]+", text.lower())
    word_lengths = {}

    for word in words:
        word_lengths[word] = len(word)

    return word_lengths


if __name__ == '__main__':
    print(long_cat_is_long("bla bla tralala 123"))
