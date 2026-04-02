def subarrSum(nums, k):
    prefix_sum = 0
    count = 0
    freq = {0: 1}

    for num in nums:
        prefix_sum += num
        if prefix_sum - k in freq:
            count += freq[prefix_sum - k]

        freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
    
    return count

# print(subarrSum([1, 1, 1], 2))  
# print(subarrSum([1, 2, 3], 3)) 

if __name__ ==  "__main__":
    n = int(input().strip())
    nums = list(map(int, input().strip().split()))
    k = int(input().strip())
    print(subarrSum(nums, k))       