def two_pointer(target: int, ls: list = [1, 3, 5, 25, 3, 2, 5]) -> list:
    """
    THIS IS TWO POINTER QUESTION PRACTICE
    """

    ls.sort()
    l = 0
    r = len(ls) - 1
    #
    # for inx, value in enumerate(ls):
    #     # l = inx ### if the target is greater increment the l
    #     # r = inx - 1 if the target is small decrease the r
    #     if target > ls[l] + ls[r]:
    #         l += 1
    #     elif target < ls[l] + ls[r]:
    #         r -= 1
    #     elif target == ls[l] + ls[r]:
    #         return [ls[l], ls[r]]
    #
    while l < r:
        if ls[l] + ls[r] > target:
            r -= 1
            continue
        elif ls[l] + ls[r] < target:
            l += 1
            continue
        return [ls[l], ls[r]]
    return []


if __name__ == "__main__":
    result = two_pointer(9, [0, 0, 0, 5, 3, 73, 1, 4])
    print(result)
