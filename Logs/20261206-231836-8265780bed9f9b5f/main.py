def factorial(n: int) -> int:
  x = 1
  if n <=1:
    return 1
  for i in range (1,n+1):
    x = x*i
  return x  
    # Add your code here

n = int(input())
print(factorial(n))