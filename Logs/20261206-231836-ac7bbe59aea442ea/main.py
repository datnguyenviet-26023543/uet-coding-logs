def hamming_distance(x: int, y: int) -> int:
  n = 0
  while x != 0 or y!= 0:
    if x%2 != y%2:
      n +=1
      x= x//2
      y= y//2
    else:
      x = x//2
      y = y//2
    # Add your code here
  return n
x, y = map(int, input().split())
print(hamming_distance(x, y))