def sum_of_digits(n: int) -> int:
  i = 0
  while n > 0:
    i += n % 10
    n = n // 10
    # Add your code here
  return i
n = int(input())
print(sum_of_digits(n))