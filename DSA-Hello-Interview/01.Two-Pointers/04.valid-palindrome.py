

s = "race a car"
# s = "A man, a plan, a canal: Panama"

def solution(s):
    left = 0
    right = len(s)-1

    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


print(solution(s))
