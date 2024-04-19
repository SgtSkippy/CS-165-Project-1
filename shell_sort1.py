def shell_sort1(nums: list[int]):
    
    # Original Shell Sequence
    gap = len(nums) // 2
    
    while gap > 0:
        # Insertion Sort with gaps
        for i in range(gap, len(nums)):
            temp = nums[i]
            j = i
            while (j >= gap and temp < nums[j - gap]):
                # Swap [j-gap] and [j]
                nums[j] = nums[j - gap]
                j -= gap
            nums[j] = temp
        # Lower gap
        gap //= 2