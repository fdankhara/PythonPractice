def is_palindrome(word):
    size = len(word)
    if size <= 1:
        return True
    elif word[0] == word[size-1]:
        return is_palindrome(word[1:-1])
    return False

print(is_palindrome('kayak'))
print(is_palindrome('noon'))
print(is_palindrome('moon'))