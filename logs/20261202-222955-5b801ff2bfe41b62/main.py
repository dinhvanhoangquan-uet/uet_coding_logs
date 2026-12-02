def spbee(a, b, ds):
  a = a.lower()
  b = b.lower()
  for goc in ds:
    c = goc.lower()
    if not b in c or len(c) < 4:
      return goc, 0
    else:
      total = 0
      if len(c) == 4:
        return goc, 1
        total += 1
      else:
        diem = len(c)
        if set(a) == set(c):
          diem += len(a)
        return goc, diem
        total += diem
word = str(input())
chubatbuoc = str(input())
n = int(input())
ds = []
for i in range(n):
  ds.append(str(input()))
  print(*spbee(word, chubatbuoc, ds))
