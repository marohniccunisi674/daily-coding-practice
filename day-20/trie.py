"""Day 20: trie.

用字典树（Trie）存一组单词：每个节点是一个字符，
从根走到某个节点的路径拼出一个前缀。
插入、查单词、查前缀都是 O(单词长度)。
"""

from __future__ import annotations


class _Node:
    __slots__ = ("children", "is_word")

    def __init__(self) -> None:
        self.children: dict[str, _Node] = {}
        self.is_word = False


class Trie:
    """字典树：insert、search、starts_with。"""

    def __init__(self) -> None:
        self._root = _Node()

    def insert(self, word: str) -> None:
        node = self._root
        for char in word:
            node = node.children.setdefault(char, _Node())
        node.is_word = True

    def _walk(self, text: str) -> _Node | None:
        node = self._root
        for char in text:
            nxt = node.children.get(char)
            if nxt is None:
                return None
            node = nxt
        return node

    def search(self, word: str) -> bool:
        """word 是否完整地存过（只是前缀不算）。"""
        node = self._walk(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        """有没有单词以 prefix 开头。"""
        return self._walk(prefix) is not None


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "banana", "band", "cat"]:
        trie.insert(word)

    assert trie.search("apple")
    assert trie.search("app")
    assert trie.search("banana")
    assert not trie.search("appl")  # 只是前缀
    assert not trie.search("bananas")
    assert not trie.search("dog")
    assert not trie.search("")

    assert trie.starts_with("app")
    assert trie.starts_with("ban")
    assert trie.starts_with("c")
    assert not trie.starts_with("dog")
    assert not trie.starts_with("apples")

    trie.insert("appl")
    assert trie.search("appl")

    print("All tests passed.")
    print("search apple:", trie.search("apple"))
    print("starts_with ban:", trie.starts_with("ban"))
    print("search dog:", trie.search("dog"))
