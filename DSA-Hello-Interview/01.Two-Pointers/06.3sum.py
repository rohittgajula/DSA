"""
nums = [-1, 0, 1, 2, -1, -4]

i != j, i != k, j != k

nums[i] + nums[j] + nums[k] == 0

"""

nums = [-1, 0, 1, 2, -1, -4]

def bruteforce(nums):
    result = set()

    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            for k in range(j+1, len(nums)):
                if nums[i] + nums[j] + nums[k] == 0:
                    result.add(tuple(sorted([nums[i], nums[j], nums[k]])))

    return [[r] for r in result]



print(bruteforce(nums))





