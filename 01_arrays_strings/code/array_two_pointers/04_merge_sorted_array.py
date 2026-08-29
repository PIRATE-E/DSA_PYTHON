def merge_into_num1(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    # Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
    # Output: [1,2,2,3,5,6]
    i = m - 1
    j = n - 1
    end_i = m + n - 1

    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[end_i] = nums1[i]
            i -= 1
        else:
            nums1[end_i] = nums2[j]
            j -= 1
        end_i -= 1


if __name__ == "__main__":
    merge_into_num1([4, 5, 9, 10, 0, 0, 0, 0], 4, [3, 9, 10, 11], 4)
