a = list(map(int, input().split()))
k = int(input())
kq = []
while len(a) > 0:
  i = a.pop(0)
  b = k - i
  if b in a and (i, b) not in kq:
    kq.append((i, b))
kq.sort()
print(kq)
    