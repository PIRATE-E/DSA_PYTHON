#   numbers = [2,7,11,15], target = 9
def twoSum(numbers: list[int], target: int) -> list[int]:
    ## find the unique pairs that eq to the target
    i = 0
    j = len(numbers) - 1
    current_unique_i_pos = -1
    pairs = []

    while i < j:
        current_sum_i_j = numbers[i] + numbers[j]
        if current_sum_i_j < target:
            i += 1
        elif current_sum_i_j > target:
            j -= 1
        elif current_sum_i_j == target and numbers[i] != numbers[current_unique_i_pos]:

            print(f"i:{i} == {numbers[i]}  ******  j:{j} == {numbers[j]}")
            pairs.append([numbers[i], numbers[j]])
            current_unique_i_pos = i
            i += 1
            j -= 1
        ## now the code is at the target but the pair is duplicate !! so just continue from there
        else:
            i += 1
            j -= 1

    return pairs


if __name__ == "__main__":
    print(twoSum([1, 1, 1, 2, 2, 3, 3, 3, 3], 4))
