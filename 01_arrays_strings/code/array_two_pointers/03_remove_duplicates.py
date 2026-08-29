def remove_dublicate(dublicates: list[int]) -> list[int]:
    l = 0
    r = 0
    unique = 1
    while r < len(dublicates) - 1:
        r += 1
        print(f"l{l}:{dublicates[l]}  --  r{r}:{dublicates[r]} ----- {dublicates}")

        if dublicates[l] == dublicates[r]:
            # keep l here
            ...
        else:
            unique += 1
            dublicates[l + 1] = dublicates[r]
            l += 1
    return dublicates[:unique]


if __name__ == "__main__":
    print(remove_dublicate([1, 1, 2]))
