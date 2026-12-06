"""Day 6: word frequency (dictionary stats).

统计一段文本中每个单词出现的次数（字典统计），
忽略大小写和标点，只保留字母和数字组成的单词。
"""

import re
from collections import Counter


def count_words(text: str) -> dict[str, int]:
    """返回单词 -> 出现次数的字典，按出现顺序保留首次出现的键。"""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return dict(Counter(words))


def most_common(counts: dict[str, int], n: int = 3) -> list[tuple[str, int]]:
    """返回出现次数最多的前 n 个 (单词, 次数)，次数相同按单词排序。"""
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


if __name__ == "__main__":
    sample = "The cat sat on the mat. The cat is happy, and the dog is happy too."
    counts = count_words(sample)
    print(counts)
    print("Most common:", most_common(counts, 3))

    assert count_words("") == {}
    assert count_words("Hello hello HELLO") == {"hello": 3}
    assert count_words("one two one") == {"one": 2, "two": 1}
    assert count_words("a-b, a! b?") == {"a": 2, "b": 2}
    assert most_common({"a": 2, "b": 5, "c": 5}, 2) == [("b", 5), ("c", 5)]
    assert most_common({}, 3) == []
    print("All tests passed.")
