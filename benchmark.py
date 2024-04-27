from insertion_sort import insertion_sort
from merge_sort import merge_sort
from shell_sort1 import shell_sort1
from shell_sort2 import shell_sort2
from shell_sort3 import shell_sort3
from shell_sort4 import shell_sort4
from hybrid_sort1 import hybrid_sort1
from hybrid_sort2 import hybrid_sort2
from hybrid_sort3 import hybrid_sort3

import csv, math, os, sys, time, random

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
def generateUniformArray(n):

    # Fisher-Yates Shuffle
    permutation = list(range(1, n + 1))  # Initalize sequence
    for i in range(n - 1, 0, -1):
        j = random.randint(0, i)
        permutation[i], permutation[j] = permutation[j], permutation[i]     # Swap X[i] and X[j]
    
    return permutation

# Generates an almost sorted permutation
def generateAlmostArray(n):
    permutation = list(range(1, n + 1))  # Initialize sequence
    numSwaps = int(2 * math.log2(n))
    for _ in range(numSwaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        while i == j:   # Prevents i and j being the same number
            j = random.randint(0, n - 1)
        permutation[i], permutation[j] = permutation[j], permutation[i]
    
    return permutation

# Generates a reverse sorted permutation
def generateReverseArray(n):
    permutation = list(range(1, n + 1))  # Initialize sequence
    permutation.reverse()
    return permutation

# Uniform Permutation Benchmark
def uniformBenchmark(sortingAlgorithm, inputSize, numIterations):
    totalCPUTime = 0

    # Generate array of size n and run sort for i iterations
    for _ in range(numIterations):
        array = generateUniformArray(inputSize)
        startCPUTime = time.process_time_ns()
        nameToFunc[sortingAlgorithm](array)
        endCPUTime = time.process_time_ns()
        totalCPUTime += endCPUTime - startCPUTime

    return totalCPUTime / numIterations

# Almost-sorted Permutation Benchmark
def almostBenchmark(sortingAlgorithm, inputSize, numIterations):
    totalCPUTime = 0

    # Generate array of size n and run sort for i iterations
    for _ in range(numIterations):
        array = generateAlmostArray(inputSize)
        startCPUTime = time.process_time_ns()
        nameToFunc[sortingAlgorithm](array)
        endCPUTime = time.process_time_ns()
        totalCPUTime += endCPUTime - startCPUTime

    return totalCPUTime / numIterations

# Reverse Permutation Benchmark
def reverseBenchmark(sortingAlgorithm, inputSize, numIterations):
    totalCPUTime = 0
    for _ in range(numIterations):
        array = generateReverseArray(inputSize)
        startCPUTime = time.process_time_ns()
        nameToFunc[sortingAlgorithm](array)
        endCPUTime = time.process_time_ns()
        totalCPUTime += endCPUTime - startCPUTime

    return totalCPUTime / numIterations

# Saves runtime data to appropriate .csv file
def saveData(algorithm, data):
    filename = algorithm + ".csv"   # Initialize filename
    mode = "w" if not os.path.exists(filename) else "a"
    
    with open(filename, mode, newline="") as file:
        writer = csv.writer(file)
        if mode == "w":
            writer.writerow(["size", "time", "permutation"])
        writer.writerows(data)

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
    averageAlmostRuntime = almostBenchmark(sortingAlgorithm, inputSize, numIterations)
    averageReverseRuntime = reverseBenchmark(sortingAlgorithm, inputSize, numIterations)

    # Store Data in CSV file
    data = [
        [inputSize, averageUniformRuntime, "uniform"],
        [inputSize, averageAlmostRuntime, "almost"],
        [inputSize, averageReverseRuntime, "reverse"]
    ]
    saveData(sortingAlgorithm, data)