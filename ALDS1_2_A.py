def swap(arr, a, b):
    temp = arr[a]
    arr[a] = arr[b]
    arr[b] = temp

def bubble(a, n):
    cnt = 0
    for i in range(1, n):
        for j in range(0, n-i):
            if a[j+1] < a[j]:
                swap(a, j, j+1)
                cnt += 1
    print(*a)
    print(cnt)
    
def main():
    n = int(input())
    a = list(map(int, input().split()))
    bubble(a, n)

if __name__ == "__main__":
    main()