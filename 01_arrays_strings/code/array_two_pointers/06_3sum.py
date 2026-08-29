def threeSum(nums: list[int]) -> list[list[int]]:
    ##   left = 0
    ##   right = len(nums)

    ### a = each item
    ### a + b + c = 0
    ### b + c = -a

    print(nums)
    nums.sort()
    triplets = []
    for inx, a in enumerate(nums):
        if (
            inx > 0 and a == nums[inx - 1]
        ):  ## checking that the current a didnt appeared previously to cause dublicated triplet
            continue
        left = inx + 1
        right = len(nums) - 1

        while left < right:
            current_sum = nums[left] + nums[right]
            if current_sum == (
                a * -1
            ):  ## value of a must be unique so its b and c would also gonna be unique
                print(
                    f"a=={a} left:{left} == {nums[left]}  ******  right:{right} == {nums[right]}"
                )

                triplets.append([a, nums[left], nums[right]])

                left += 1
                right -= 1

                while (
                    left < right and nums[left] == nums[left - 1]
                ):  ## move left upto non duplicate value of the left
                    left += 1
                while (
                    right > left and nums[right] == nums[right + 1]
                ):  ## move right upto non duplicate value of the right
                    right -= 1

            elif current_sum < (a * -1):
                left += 1
            elif current_sum > (a * -1):
                right -= 1
    return triplets


if __name__ == "__main__":
    print(threeSum([0, 0, 0, 0, 0]))
