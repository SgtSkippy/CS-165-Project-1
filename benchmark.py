from insertion_sort import insertion_sort
from merge_sort import merge_sort
from shell_sort1 import shell_sort1
from shell_sort2 import shell_sort2
from shell_sort3 import shell_sort3
from shell_sort4 import shell_sort4
from hybrid_sort1 import hybrid_sort1
from hybrid_sort2 import hybrid_sort2
from hybrid_sort3 import hybrid_sort3

import os, sys, time, random

# Set seed for reproducibility
random.seed(123)

# Dictionary of sorting algorithms
nameToFunc = {
    "insertion" : insertion_sort,
    "merge" : merge_sort,
    "shell1" : shell_sort1,
    "shell2" : shell_sort2,
    "shell3" : shell_sort3,
    "shell4" : shell_sort4,
    "hybrid1" : hybrid_sort1,
    "hybrid2" : hybrid_sort2,
    "hybrid3" : hybrid_sort3
}

# Generates a uniformly distributed permutation
def generateUniformArray(size):

    # Fisher-Yates Shuffle
    permutation = list(range(1, size + 1))  # Initalize sequence
    for i in range(size - 1, 0, -1):
        j = random.randint(0, i)
        permutation[i], permutation[j] = permutation[j], permutation[i]     # Swap X[i] and X[j]
    
    return permutation

# Generates an almost sorted permutation
def generateAlmostArray(size):
    permutation = list(range(1, size + 1))  # Initialize sequence
    numSwaps = int(2 * (size.bit_length()))
    for _ in range(numSwaps):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        while i == j:   # Prevents i and j being the same number
            j = random.randint(0, size - 1)
        permutation[i], permutation[j] = permutation[j], permutation[i]
    
    return permutation

# Generates a reverse sorted permutation
def generateReverseArray(size):
    permutation = list(range(1, size + 1))  # Initialize sequence

    return permutation.reverse()

# Uniform Permutation Benchmark
def uniformBenchmark(sortingAlgorithm, inputSize, numIterations):
    totalTimeElapsed = 0

    return totalTimeElapsed / numIterations

# Almost-sorted Permutation Benchmark
def almostBenchmark(sortingAlgorithm, inputSize, numIterations):
    pass

# Reverse Permutation Benchmark
def reverseBenchmark(sortingAlgorithm, inputSize, numIterations):
    pass

if __name__ == "__main__":
    
    # Program usage error handling
    if len(sys.argv) != 4:
        print("USAGE: python benchmark.py [sorting_algorithm] [input_size] [num_of_iterations]")
        sys.exit(1)
    
    # Gather input parameters
    sortingAlgorithm = sys.argv[1]
    inputSize = int(sys.argv[2])
    numIterations = int(sys.argv[3])

    # Input error handling
    if sortingAlgorithm not in nameToFunc.keys():
        print("Invalid sorting algorithm! Valid sorting algorithms include:")
        print([algorithm for algorithm in nameToFunc.keys()])
        sys.exit(1)
    if inputSize < 0:
        print("Input size cannot be less than 0!")
        sys.exit(1)
    if numIterations < 1:
        print("Number of iterations cannot be less than 1!")
        sys.exit(1)

    # Benchmarking
    averageUniformRuntime = uniformBenchmark(sortingAlgorithm, inputSize, numIterations)