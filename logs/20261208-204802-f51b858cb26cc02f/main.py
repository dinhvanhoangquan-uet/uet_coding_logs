name = str(input())
sinh_nhat = input()
current_year = int(input())
nam_sinh = int(sinh_nhat[6:])
age = current_year - nam_sinh
if age > 0:
  d={
    "name": name,
    "age": age
  }
  print(d)
else:
  print(f"Calculated age is negative ({age})!")