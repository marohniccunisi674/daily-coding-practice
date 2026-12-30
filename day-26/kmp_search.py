"""Day 26: String matching with the Knuth-Morris-Pratt (KMP) algorithm.

Given a text and a pattern, return the start index of every (possibly
overlapping) occurrence of the pattern in the text. The LPS (longest
proper prefix which is also a suffix) table lets the search skip ahead
on a mismatch instead of restarting, giving O(n + m) time.
"""


def build_lps(pattern: str) -> list:
    """Return the LPS table for pattern: lps[i] is the length of the
    longest proper prefix of pattern[:i+1] that is also a suffix."""
    lps = [0] * len(pattern)
    length = 0  # length of the current longest prefix-suffix
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length:
            length = lps[length - 1]  # fall back, do not advance i
        else:
            i += 1  # lps[i] stays 0
    return lps


def kmp_search(text: str, pattern: str) -> list:
    """Return start indices of all occurrences of pattern in text.

    Overlapping matches are included. An empty pattern raises
    ValueError; a pattern longer than the text simply matches nowhere.
    """
    if not pattern:
        raise ValueError("pattern must not be empty")
    if len(pattern) > len(text):
        return []

    lps = build_lps(pattern)
    matches = []
    j = 0  # characters of pattern matched so far
    for i, ch in enumerate(text):
        while j and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]  # keep going so overlaps are found
    return matches


def _tests() -> None:
    assert build_lps("ababaca") == [0, 0, 1, 2, 3, 0, 1]
    assert build_lps("aaaa") == [0, 1, 2, 3]
    assert build_lps("abc") == [0, 0, 0]

    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert kmp_search("aaaaa", "aa") == [0, 1, 2, 3]  # overlaps
    assert kmp_search("hello world", "o") == [4, 7]
    assert kmp_search("abc", "abc") == [0]
    assert kmp_search("abc", "d") == []
    assert kmp_search("ab", "abc") == []
    assert kmp_search("", "a") == []

    try:
        kmp_search("abc", "")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for empty pattern")

    print("All tests passed.")
    print(f"kmp_search('ababcabcabababd', 'ababd') = "
          f"{kmp_search('ababcabcabababd', 'ababd')}")


if __name__ == "__main__":
    _tests()
