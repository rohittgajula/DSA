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

def bruteforce(nums, val):
    res = []
    # ans = 0
    for i in range(len(nums)):
        if nums[i] != val:
            res.append(nums[i])
            print(f"nums[{i}]: {len(res)}")
            print(len(res))
    return len(res)

# print(solution(nums, val))
print(bruteforce(nums, val))

