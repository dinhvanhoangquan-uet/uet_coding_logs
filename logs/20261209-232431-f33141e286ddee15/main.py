n = int(input())
s = []
for i in range(n):
  key, value = input().split()
  value = int(value)
  s.append((key, value))
k = int(input())
d = []
for a, b in s.sort():
  if b > k:
    print(a,b)
    d.append(a)
if len(d) == 0:
  print("EMPTY")
 