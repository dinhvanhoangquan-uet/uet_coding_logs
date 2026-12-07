ds = tuple(map(int, input().split()))
chan = []
le = []
for x in ds:
  if x % 2 == 0:
    chan.append(x)
  else:
    le.append(x)
print(tuple(chan))
print(tuple(le))
    