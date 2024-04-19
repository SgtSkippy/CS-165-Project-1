def shell_sort4(nums: list[int]):
    
    # Sequence A036562: 4^(k+1) + 3 * 2^k + 1, plus the value 1
    gaps = [1]
    k = 0
    while 4**(k+1)+3*2**k+1 < len(nums):
        gaps.append(4**(k+1)+3*2**k+1)
        k += 1
    
    for gap in reversed(gaps):
        # Insertion Sort with gaps
        for i in range(gap, len(nums)):
            temp = nums[i]
            j = i
            while (j >= gap and temp < nums[j - gap]):
                # Swap [j-gap] and [j]
                nums[j] = nums[j - gap]
                j -= gap
            nums[j] = temp