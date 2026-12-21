from exercises import celsius_to_fahrenheit, count_vowels, fizzbuzz, is_prime


def test_all():
    assert celsius_to_fahrenheit(100) == 212
    assert fizzbuzz(15)[-1] == "FizzBuzz"
    assert [n for n in range(12) if is_prime(n)] == [2, 3, 5, 7, 11]
    assert count_vowels("Lagos") == 2
