a = eval(input())
b = eval(input())
d = {}
for k in sorted(set(a) | set(b)):
  if k in a and k in b:
    d[k] = a[k] +b[k]
  elif k in a:
    d[k] = a[k]
  else:
    d[k] = b[k]
print(d)