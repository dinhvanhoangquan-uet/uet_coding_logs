n = int(input())
s = []
for i in range(n):
  key, value = input().split()
  value = int(value)
  s.append((key, value))
k = int(input())
for a, b in s:
  if b > k:
    print(a,b)
  else:
    print("EMPTY")
  