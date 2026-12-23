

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
    i = m-1
    j = n-1
    k = m+n-1
    
    while i >= 0 and j >= 0:
        if nums2[j] > nums1[i]:
            nums1[k] = nums2[j]
            k -= 1
            j -= 1
        elif nums2[j] < nums1[i]:
            nums1[k] = nums1[i]
            k -= 1
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        
    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1
        
    return nums1


print(optimal(nums1, m, nums2, n))


print(bruteforce(nums1, m, nums2, n))

