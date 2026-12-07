a = tuple(map(int, input().split()))
k = int(input())
print(a[k:]+a[:k])