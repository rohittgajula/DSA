"""
nums = [-1, 0, 1, 2, -1, -4]

i != j, i != k, j != k

nums[i] + nums[j] + nums[k] == 0

"""

nums = [-1, 0, 1, 2, -1, -4]

# def bruteforce(nums):
#     result = set()

#     for i in range(len(nums)):
#         for j in range(i+1, len(nums)):
#             for k in range(j+1, len(nums)):
#                 if nums[i] + nums[j] + nums[k] == 0:
#                     result.add(tuple(sorted([nums[i], nums[j], nums[k]])))

#     return [[r] for r in result]

# print(bruteforce(nums))



def optimalApproach(nums):
    nums.sort()
    n = len(nums)
    result = []

    for i in range(n-2):
        if nums[i] > 0:
            break
        elif i > 0 and nums[i] == nums[i-1]:
            continue

        low = i+1
        high = n-1
        while low < high:
            summ = nums[i] + nums[low] + nums[high]
            if summ == 0:
                result.append([nums[i], nums[low], nums[high]])
                low += 1
                high -= 1
                while low < high and nums[low] == nums[low-1]:
                    low += 1
                while low < high and nums[high] == nums[high+1]:
                    high -= 1
            elif summ < 0:
                low += 1
            else:
                high -= 1
    return result

print(optimalApproach(nums))




