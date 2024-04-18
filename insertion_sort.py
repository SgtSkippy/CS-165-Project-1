# Example file: insertion_sort.py

# Each sorting function should accept a list of integers as the single required
# parameter, as shown below. The input list should be sorted upon completion.
def insertion_sort(nums: list[int]):
	i = 1
	while i < len(nums):
		j = i
		while j > 0 and nums[j - 1] > nums[j]:
			# Swap [j-1] and [j]
			k = nums[j - 1]
			nums[j - 1] = nums[j]
			nums[j] = k
			j -= 1
		i += 1