from typing import List


def numOfSubarrays(arr: List[int], k: int, threshold: int) -> int:
    if len(arr) < k:
        return 0

    current_avg = sum(arr[:k]) / k

    above_threshold_counter = 0 if current_avg < threshold else 1

    low = 0
    high = k

    while high <= len(arr) - 1:
        current_avg += float((arr[high] / k) - arr[high - k] / k)

        if current_avg >= threshold:
            above_threshold_counter += 1

        low += 1
        high += 1
    return above_threshold_counter


if __name__ == "__main__":
    print(numOfSubarrays([2, 2, 2, 2, 5, 5, 5, 8], k=3, threshold=4))
