"""Day 1: palindrome check.

判断一个字符串忽略大小写和非字母数字字符后，是否为回文。
"""

def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    examples = [
        "Racecar",
        "hello",
        "A man, a plan, a canal: Panama",
        "No 'x' in Nixon",
        "12321",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")

    assert is_palindrome("Racecar") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("12321") is True
    assert is_palindrome("") is True
    assert is_palindrome("ab") is False
    print("All tests passed.")
