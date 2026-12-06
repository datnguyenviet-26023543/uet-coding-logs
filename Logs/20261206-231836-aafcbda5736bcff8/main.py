def is_perfect_number(x:int) -> bool:
  n = 0
  for i in range(1,x):
    if x % i ==0:
      n +=i
  if x == n:
    return True
  return False   
    # Add your code here

x = int(input())
print(is_perfect_number(x))