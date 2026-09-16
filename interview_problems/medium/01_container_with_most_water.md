# 🌊 Interview Problem: Container With Most Water (LeetCode #11 - Medium)

## 🌍 Real-World Hook

Imagine designing a hydroelectric dam or storage tank with vertical walls of varying heights. You want to choose two wall locations that will trap the **maximum volume of water** without overflowing.

## 📋 Problem Description

You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the `i-th` line are `(i, 0)` and `(i, height[i])`.

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return *the maximum amount of water a container can store*.

**Note:** You may not slant the container.

### Example 1:

```text
Input: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49
Explanation: The vertical lines are at index 1 (height 8) and index 8 (height 7). 
The distance (width) between them is 8 - 1 = 7.
The height of water is min(8, 7) = 7.
Area = 7 * 7 = 49.
```

### Example 2:

```text
Input: height = [1, 1]
Output: 1
```

## 🔑 Mathematical Formula

$$\text{Area} = \min(\text{height}[l], \text{height}[r]) \times (r - l)$$

## 💡 Two-Pointer Strategy Hint

1. Start `left = 0` and `right = len(height) - 1` (maximum possible width).
2. Calculate the area and track the maximum area seen so far.
3. **Deciding which pointer to move:** Water height is limited by the **shorter** wall. Moving the taller wall will never increase the water level (it remains bottlenecked by the shorter wall) while the width decreases. So, to search for a potentially larger container, always move the pointer pointing to the **shorter wall** inward!
