s="Python"
text=s.lower()
if text == text[::-1] :
    print(f'"{s}" is a palindrome')
else :
    print(f'"{s}" is not a palindrome')