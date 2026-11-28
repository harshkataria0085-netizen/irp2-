def count_pairs(values, target_sum):
    frequency = {}
    total = 0

    for value in values:
        needed = target_sum - value
        total += frequency.get(needed, 0)
        frequency[value] = frequency.get(value, 0) + 1

    return total


def main():
    n, k = map(int, input().split())
    values = list(map(int, input().split()))
    print(count_pairs(values[:n], k))


if __name__ == "__main__":
    main()
