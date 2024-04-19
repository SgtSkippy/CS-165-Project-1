from insertion_sort import insertion_sort
from merge_sort import merge

def hybrid_sort3(nums: list[int]):
    n = len(nums)
    h = n**0.6

    if n > h:
        # Divide array into two halves
        mid = n // 2
        left = nums[:mid]
        right = nums[mid:]

        # Recursively sort two halves
        hybrid_sort3(left)
        hybrid_sort3(right)

        # Merge sorted halves
        merge(nums, left, right)
    else:
        insertion_sort(nums)