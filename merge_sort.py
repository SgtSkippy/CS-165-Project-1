def merge_sort(nums: list[int]):
    print(nums)
    n = len(nums)
    if n > 1:

        # Divide array into two halves
        mid = n // 2
        left = nums[0:mid]
        right = nums[mid:n]

        # Recursively sort two halves
        merge_sort(left)
        merge_sort(right)

        # Merge sorted halves
        merge(nums, left, right)

def merge(nums, left, right):
    i = 0
    j = 0
    k = 0

    # Insert sorted elements
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            print(f"Appending {left[i]}")
            nums[k] = left[i]
            i += 1
        else:
            print(f"Appending {right[j]}")
            nums[k] = right[j]
            j += 1
        k += 1
        
    # Insert remaining elements of left
    while i < len(left):
        print(f"Appending {left[i]}")
        nums[k] = left[i]
        i += 1
        k += 1

    # Insert remaining elements of right
    while j < len(right):
        print(f"Appending {right[j]}")
        nums[k] = right[j]
        j += 1
        k += 1