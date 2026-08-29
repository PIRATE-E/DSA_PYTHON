from typing import List


def maxScore(cardPoints: List[int], k: int) -> int:
    ## strategy make low to the middle and move high from middle left onwards until low become -1 and high would be then -k
    # its sliding from middle upto most right starting !! so we can cover all the
    # [1, 2] + [1]
    # [1] + [6, 1]
    # [5, 6, 1]
    #
    #

    if len(cardPoints) <= k:
        return sum(cardPoints)

    low = k - 1
    high = low - k

    # prime
    current_points = sum(cardPoints[0:k])
    print(
        f"prime subarray:{cardPoints[0:k]} **** current_points == {sum(cardPoints[0:k])} **** low:{low}==={cardPoints[low]} ***** high{high}==={cardPoints[high]}"
    )
    max_points = current_points

    while low > -1:
        current_points += cardPoints[high]
        current_points -= cardPoints[low]

        max_points = max(max_points, current_points)

        high -= 1
        low -= 1
        print(
            f"current_points={current_points} **** low:{low}=={cardPoints[low]} **** high:{high} == {cardPoints[high]}"
        )

    return max_points


if __name__ == "__main__":
    print(maxScore([1, 2, 3, 4, 5, 6, 1], 3))
