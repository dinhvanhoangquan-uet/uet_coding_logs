a = list(map(int, input().split()))
k = int(input())
kq = []
while len(a) > 0:
  i = a.pop(0)
  b = k - i
  if b in a and (i, b) not in kq:
    kq.append((i, b))
for x in range(len(kq)):
  if int(kq[i][0]) > int(kq[i+1][0]):
    kq[i+1] = kq[i]
print(kq)
    