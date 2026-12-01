def is_palindrome(text: str) -> bool:
    text = text.lower()
    text = text.replace(" ", "")
    return text == text[::-1]
assert is_palindrome("лёша на полке клопа нашёл") == True
assert is_palindrome("шалаш") == True
assert is_palindrome("привет") == False
assert is_palindrome("") == True#  Проверка на пустую строку
assert is_palindrome("а") == True# Проверка одного символа (всегда палиндром)
assert is_palindrome("А роза упала на лапу Азора") == True