def shell_sort2(nums: list[int]):
    
    # Sequence A083318: 2^k + 1 for k = log n, ..., 3, 2, 1, plus the value 1
    gaps = [1]
    k = 1
    while 2**k < len(nums):
        gaps.append(2**k + 1)
        k += 1
    gaps.reverse()
    
    for gap in gaps:
        # Insertion Sort with gaps
        for i in range(gap, len(nums)):
            temp = nums[i]
            j = i
            while (j >= gap and temp < nums[j - gap]):
                # Swap [j-gap] and [j]
                nums[j] = nums[j - gap]
                j -= gap
            nums[j] = temp