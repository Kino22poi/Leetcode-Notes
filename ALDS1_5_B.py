def merge(a, low, mid, high):
    temp = a[low:mid+1]
    i, j, k = 0, mid+1, low
    cnt = 0
    while i < len(temp) and j <= high:
        if temp[i] <= a[j]:
            a[k] = temp[i]
            i += 1
        else:
            a[k] = a[j]
            j += 1
        k += 1
        cnt += 1
    while i < len(temp):
        a[k] = temp[i]
        i += 1
        k += 1
        cnt += 1
    cnt += high - j + 1
    return cnt

def merge_sort(a, low, high):
    if low >= high:
        return 0
    mid = low + (high-low) // 2
    left = merge_sort(a, low, mid)
    right = merge_sort(a, mid+1, high)
    return left + right + merge(a, low, mid, high)

def main():
    n = int(input())
    a = list(map(int, input().split()))
    cnt = merge_sort(a, 0, n-1)
    print(*a)
    print(cnt)

if __name__ == "__main__":
    main()