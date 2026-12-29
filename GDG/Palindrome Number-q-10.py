def is_palindrome(x):
    if x < 0:
        return False
    s = str(x)
    return s == s[::-1]

print(is_palindrome(121))   # True
print(is_palindrome(-121))  # False
