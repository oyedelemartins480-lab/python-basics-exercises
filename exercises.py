"""Small exercises on variables, loops and functions."""


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        out.append("Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0) or str(i))
    return out


def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n**0.5) + 1))


def count_vowels(text):
    return sum(ch in "aeiou" for ch in text.lower())


if __name__ == "__main__":
    print(celsius_to_fahrenheit(30))
    print(" ".join(fizzbuzz(15)))
    print([n for n in range(30) if is_prime(n)])
    print(count_vowels("University of Lagos"))
