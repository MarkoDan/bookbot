def get_num_words(words):
    count = len(words.split())
    return count


def get_num_chars(words):
    char_count = {}

    for char in words.lower():
        if char.isalpha():  # only count alphabetic chars
            char_count[char] = char_count.get(char, 0) + 1

    return char_count


def sort_on(item):
    return item["num"]


def chars_sorted_list(char_count):
    char_list = [{"char": c, "num": n} for c, n in char_count.items()]
    char_list.sort(key=sort_on, reverse=True)
    return char_list
