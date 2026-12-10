from pathlib import Path
from collections import Counter
import sys

def read_input(input_path):

    if input_path.is_file():
        with open(input_path, "r", encoding="utf-8") as file:
            lines = file.read().splitlines()
        return [int(line) for line in lines]
    else:
        sys.exit(f"Error: '{input_path}' not found. Exiting")

def fetch_most_common_ids(ids, n_most_common) -> list[int]:
    if n_most_common <= 0 or len(set(ids)) < n_most_common:
        return None

    return [item for item, _ in Counter(ids).most_common(n_most_common)]

def fetch_least_common_ids(ids, n_least_common) -> list[int]:
    if n_least_common <= 0 or len(set(ids)) < n_least_common:
        return None

    return [item for item, _ in Counter(ids).most_common()[:-n_least_common-1:-1]]

def calc_product(values):
    if not values:
        return None
    product = 1
    for value in values:
        product *= value

    return product

def main():
    n_most_common = 3
    n_least_common = 3
    # input_path = Path("day_1") / "example_input.txt"
    input_path = Path("day_1") / "part_a_input.txt"
    
    data = read_input(input_path)


    most_common_ids = fetch_most_common_ids(data, n_most_common)
    least_common_ids = fetch_least_common_ids(data, n_least_common)

    most_common_ids_product = calc_product(most_common_ids)
    least_common_ids_product = calc_product(least_common_ids)

    print(f"Most Common ID's Product: {most_common_ids_product}")
    print(f"Least Common ID's Product: {least_common_ids_product}")

if __name__ == "__main__":
    main()