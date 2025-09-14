from collections import deque


def is_palindrome(s: str) -> bool:
    normalized = "".join(ch.lower() for ch in s if ch != " ")
    d = deque(normalized)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


if __name__ == "__main__":
    tests = [
        "racecar",
        "A nut for a jar of tuna",
        "Was it a car or a cat I saw",
        "not a palindrome",
        "А роза упала на лапу Азора",
    ]
    for t in tests:
        print(f"{t!r} -> {is_palindrome(t)}")
