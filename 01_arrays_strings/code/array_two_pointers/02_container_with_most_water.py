import sys


def max_height(height_ls: list) -> tuple:
    """
    LeetCode #11: Container With Most Water
    ---------------------------------------
    Pattern: Two Pointers (Opposite Direction)
    Time Complexity: O(N) - single pass through the heights array
    Space Complexity: O(1) - constant extra memory

    Strategy:
    - Start with maximum width (left at 0, right at end of array).
    - Water area is bottlenecked by the shorter wall: area = (right - left) * min(height[left], height[right]).
    - Always move the pointer at the shorter wall inward, looking for a taller wall to compensate for decreasing width.
    """
    l = 0
    r = len(height_ls) - 1

    last_max_area = 0
    last_max_area_l = 0
    last_max_area_r = len(height_ls) - 1

    while l < r:
        width = r - l
        height = min(height_ls[r], height_ls[l])
        area = height * width

        # Track the largest water volume seen so far
        if last_max_area <= area:
            last_max_area = area
            last_max_area_l = l
            last_max_area_r = r

        # Move the pointer of the shorter wall inward
        if height_ls[l] < height_ls[r]:
            l += 1
        else:
            r -= 1

    return last_max_area, height_ls[last_max_area_l], height_ls[last_max_area_r]


if __name__ == "__main__":
    print(max_height([1, 8, 6, 2, 5, 4, 8, 3, 7]))

