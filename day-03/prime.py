"""Day 3: 素数判断 (prime number check)

判断一个整数是否为素数，并用埃拉托斯特尼筛法列出指定范围内的全部素数。

素数：大于 1，且除了 1 和自身外没有其他正因数的整数。
"""


def is_prime(n: int) -> bool:
    """判断 n 是否为素数（6k ± 1 试除法）。"""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    # 大于 3 的素数必为 6k ± 1 的形式，只需试除到 sqrt(n)
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def primes_up_to(limit: int) -> list[int]:
    """返回所有 <= limit 的素数（埃拉托斯特尼筛法）。"""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= limit:
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
        p += 1
    return [n for n, prime in enumerate(sieve) if prime]


if __name__ == "__main__":
    # 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(25) is False
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-7) is False
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert primes_up_to(1) == []
    assert len(primes_up_to(100)) == 25
    print("All tests passed.")

    print("2 是素数吗？", is_prime(2))
    print("97 是素数吗？", is_prime(97))
    print("100 以内的素数：", primes_up_to(100))
