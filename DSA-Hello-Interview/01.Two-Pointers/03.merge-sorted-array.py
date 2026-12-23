

nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3


def bruteforce(nums1, m, nums2, n):
    res = []

    for i in range(m):
        res.append(nums1[i])

    for j in range(n):
        res.append(nums2[j])

    res.sort()
    return res


def optimal(nums1, m, nums2, n):
    pass


print(bruteforce(nums1, m, nums2, n))

