"""
nums = [3, 2, 2, 3]
val = 3
"""

nums = [3, 2, 2, 3]
val = 3

def solution(nums, val):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != val:
            nums[slow] = nums[fast]
            slow += 1
    return slow


print(solution(nums, val))

