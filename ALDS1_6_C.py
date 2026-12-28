def quicksort(a, low, high):
    if low >= high:
        return 0
    pivot = a[high][0]
    i = low - 1
    for j in range(low, high):
        if a[j][0] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    quicksort(a, low, i)
    quicksort(a, i+2, high)
    
def main():
    n = int(input())
    cards = []
    for _ in range(n):
        s, v = input().split()
        cards.append((int(v), s))
    quicksort(cards, 0, n-1)
    print(*cards)

if __name__ == "__main__":
    main()