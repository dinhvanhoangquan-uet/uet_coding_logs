s = input().split()
ds = []
for i in s:
  i = int(i)
  ds.append(i)
  while s[i] < s[i+1] and len(ds) < len(s):
    print("Tang")
    
    