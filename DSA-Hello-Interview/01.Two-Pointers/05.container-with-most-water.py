

"""
CONTAINER WITH MOST WATER

height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
o/p = 49

"""

height = [1, 8, 6, 2, 5, 4, 8, 3, 7]


def solution(height):
    left = 0
    right = len(height)-1
    result = 0

    while left < right:
        diff = right - left
        area = min(height[left], height[right]) * diff
        result = max(result, area)

        if height[left] <= height[right]:
            left += 1
        else:
            right -= 1

    return result


print(solution(height))

