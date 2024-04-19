from insertion_sort import insertion_sort
from merge_sort import merge_sort
from shell_sort1 import shell_sort1
from shell_sort2 import shell_sort2
from shell_sort3 import shell_sort3
from shell_sort4 import shell_sort4
from hybrid_sort1 import hybrid_sort1
from hybrid_sort2 import hybrid_sort2
from hybrid_sort3 import hybrid_sort3

import random

random.seed(123)
nums = random.sample(range(1, 100), 50)

# insertion_sort(nums)
# merge_sort(nums)
# shell_sort1(nums)
# shell_sort2(nums)
# shell_sort3(nums)
# shell_sort4(nums)
# hybrid_sort1(nums)
# hybrid_sort2(nums)
hybrid_sort3(nums)

print(nums)