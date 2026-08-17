def find_missing_number(arr):
    n = len(arr) + 1

    total = n * (n + 1) // 2
    current = sum(arr)

    return total - current


arr = list(map(int, input().split()))

print(find_missing_number(arr))
