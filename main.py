from insertion_sort import insertion_sort
from merge_sort import merge_sort
from shell_sort1 import shell_sort1
from shell_sort2 import shell_sort2

nums = [57, 21, 89, 43, 68, 31, 94, 12, 76, 50,
  36, 85, 62, 19, 90, 34, 71, 26, 83, 58,
  47, 10, 52, 39, 84, 67, 45, 73, 32, 91,
  81, 54, 23, 86, 15, 74, 60, 48]

# insertion_sort(nums)
# merge_sort(nums)
# shell_sort1(nums)
shell_sort2(nums)

print(nums)