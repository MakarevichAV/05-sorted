from time import time
from sum_two import is_sum_two1, is_sum_two2

if __name__ == "__main__":
    large_numbers = list(range(1, 100_000))
    print(f"Testing with {len(large_numbers)} numbers")
    target_sum = 200_000

    start_time = time()
    res = is_sum_two1(large_numbers, target_sum)
    end_time = time()
    print(f"Time taken 1: {end_time - start_time}")
    start_time = time()
    res2 = is_sum_two2(large_numbers, target_sum)
    end_time = time()
    print(f"Time taken 2: {end_time - start_time}")