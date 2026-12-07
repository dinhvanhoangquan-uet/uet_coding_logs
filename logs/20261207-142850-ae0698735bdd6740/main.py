ds = tuple(map(int, input().split()))
chan = tuple()
le = tuple()

for x in ds:
  if x % 2 == 0:
    chan.append(x)
  else:
    le.append(x)
print(chan)
print(le)
    