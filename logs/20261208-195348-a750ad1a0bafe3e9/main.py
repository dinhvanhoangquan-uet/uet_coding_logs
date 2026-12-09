s = list(map(int, input().split()))
ds = []
for i in s[:len(s)]:
  ds.append(i)
  dem1 = 0
  if s[i] < s[i+1] and len(ds) < len(s):
    dem1 += 1
  if dem1 == len(s) - 1:
    print("Tang")
    
    