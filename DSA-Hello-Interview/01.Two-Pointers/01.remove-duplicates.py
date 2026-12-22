
"""
modify in-place
"""

nums = [1, 1, 2]


def solution(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[slow] != nums[fast]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


print(solution(nums))
