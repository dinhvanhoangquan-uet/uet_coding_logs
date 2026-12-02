def swap(a, b) -> (int, int):
  return b, a  

x, y = map(int, input().split())
print(*swap(x, y))