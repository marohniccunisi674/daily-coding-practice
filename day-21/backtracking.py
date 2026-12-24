"""Day 21: Backtracking (subsets and permutations).

Backtracking builds a candidate step by step, records it when it is
complete, then undoes the last choice and tries the next one. The
"choose -> explore -> undo" rhythm is the whole pattern.
"""


def subsets(nums):
    """Return all subsets of nums (order of subsets does not matter)."""
    result = []
    path = []

    def dfs(start):
        result.append(list(path))
        for i in range(start, len(nums)):
            path.append(nums[i])  # choose
            dfs(i + 1)            # explore
            path.pop()            # undo

    dfs(0)
    return result


def permutations(nums):
    """Return all permutations of nums (nums has distinct values)."""
    result = []
    path = []
    used = [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            result.append(list(path))
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])  # choose
            dfs()                 # explore
            path.pop()            # undo
            used[i] = False

    dfs()
    return result


if __name__ == "__main__":
    assert subsets([]) == [[]]
    assert sorted(map(tuple, subsets([1, 2, 3]))) == sorted(
        map(tuple, [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    )
    assert len(subsets([1, 2, 3, 4])) == 16

    assert permutations([1]) == [[1]]
    assert sorted(permutations([1, 2, 3])) == sorted(
        [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    )
    assert len(permutations([1, 2, 3, 4])) == 24

    print("All tests passed.")
    print("subsets([1, 2, 3]) =", subsets([1, 2, 3]))
    print("permutations([1, 2, 3]) =", permutations([1, 2, 3]))
