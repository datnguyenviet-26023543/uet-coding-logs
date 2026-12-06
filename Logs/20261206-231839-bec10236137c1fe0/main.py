def is_isomorphic(a: str, b: str) -> bool:
  bang = {}
  trung = set()
  # Add your code here
  for i in range (0,len(a)):
    x = a[i]
    y = b[i]
    if x in bang:
      if bang[x] != y:
        return False
    else:
      if y in trung:
        return False
    bang[x] = y
    trung.add(y)
  return True 
a, b = input().split()
print(is_isomorphic(a, b))