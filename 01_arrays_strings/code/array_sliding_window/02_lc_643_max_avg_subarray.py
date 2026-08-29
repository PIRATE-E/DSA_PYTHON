def findMaxAverage(nums: list[int], k: int) -> float:
    if len(nums) < k:
        return 0.0

    low = 0
    high = k

    current_avg = sum(nums[:high]) / k

    max_avg = current_avg

    while high <= len(nums) - 1:
        ## NOTE: strategy insert high element like element / k and remove element by removing the actual everage !! so maintain the sum of the all elements everage !
        ### 1 /4 + 3 /4 + 5 /4 + 64 / 4 etc and remove

        # current_avg += nums[high] / k
        # current_avg -= nums[low] / k

        current_avg += float((nums[high] / k) - nums[high - k] / k)

        max_avg = max(max_avg, current_avg)
        low += 1
        high += 1

    return max_avg


if __name__ == "__main__":
    print(findMaxAverage([1, 3, 5, 64, 3, 7, -24, 6], 4))
