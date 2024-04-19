def shell_sort3(nums: list[int]):
    if len(nums) == 0:
        return
    
    # Sequence A003586: 2^i*3^j with i, j >= 0
    gaps = [1]
    e2, e3 = 0, 0
    less_than_n = True
    while less_than_n:
        for _ in range(1, len(nums)):
            next_num = min(2 * gaps[e2], 3 * gaps[e3])
            if next_num > len(nums):
                less_than_n = False
                break
            gaps.append(next_num)
            if next_num == 2 * gaps[e2]:
                e2 += 1
            if next_num == 3 * gaps[e3]:
                e3 += 1
    
    print(gaps)
    for gap in reversed(gaps):
        print(gap)
        # Insertion Sort with gaps
        for i in range(gap, len(nums)):
            temp = nums[i]
            j = i
            while (j >= gap and temp < nums[j - gap]):
                # Swap [j-gap] and [j]
                nums[j] = nums[j - gap]
                j -= gap
            nums[j] = temp