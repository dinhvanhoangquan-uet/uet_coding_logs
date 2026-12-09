name = str(input())
sinh_nhat = input()
current_year = int(input())
d = {}
nam_sinh = int(sinh_nhat[6:])
d[name] = d.get(name, 0) + 1
d[age] = d.get(age, 0) + 1
tuoi = current_year - nam_sinh
if tuoi > 0:
  d[age] = tuoi
  print(d)
else:
  print(f"Calculated age is negative ({tuoi})!")