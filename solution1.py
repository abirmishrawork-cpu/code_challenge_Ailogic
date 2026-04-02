def countSmall(nums):
    def binary_search(arr, target):
        left, right = 0, len(arr)
        while left < right:
            mid = (left + right) // 2
            if arr[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left

    sorted_list = []
    result = []

    for i in range(len(nums) - 1, - 1, -1):
        idx = binary_search(sorted_list, nums[i])
        result.append(idx)
        sorted_list.insert(idx, nums[i])
    return result[::-1]


if __name__ == "__main__":
    n = int(input().strip())
    nums = list(map(int, input().strip().split()))
    print(countSmall(nums))

# print(countSmall([5,2,6,1]))

    