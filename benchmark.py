from insertion_sort import insertion_sort
from merge_sort import merge_sort
from shell_sort1 import shell_sort1
from shell_sort2 import shell_sort2
from shell_sort3 import shell_sort3
from shell_sort4 import shell_sort4
from hybrid_sort1 import hybrid_sort1
from hybrid_sort2 import hybrid_sort2
from hybrid_sort3 import hybrid_sort3

import os, sys, time, timeit, random

random.seed(123)
nums = [random.randint(1, 100000) for _ in range(1000)]

CPUStartTime = time.process_time_ns()
insertion_sort(nums)
CPUEndTime = time.process_time_ns()

totalTimeElapsed = CPUEndTime - CPUStartTime

print(totalTimeElapsed)