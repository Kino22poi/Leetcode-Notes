def swap(arr, a, b):
    temp = arr[a]
    arr[a] = arr[b]
    arr[b] = temp

def selection(a, n):
    cnt = 0
    for i in range(n-1):
        min = a[i]
        for j in range(i+1, n):
            if a[j] < min:
                min = j
        if min != i:
            swap(a, min, i)
            cnt += 1
    print(*a)
    print(cnt)
    
def main():
    n = int(input())
    a = list(map(int, input().split()))
    selection(a, n)

if __name__ == "__main__":
    main()