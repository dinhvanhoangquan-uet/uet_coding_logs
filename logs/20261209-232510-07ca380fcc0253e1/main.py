n = int(input())
s = {}
for i in range(n):
  key, value = input().split()
  s[key] = int(value)
k = int(input())
d = []
for a, b in s.items():
  if b > k:
    print(a,b)
    d.append(a)
if len(d) == 0:
  print("EMPTY")
 