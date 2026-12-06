def index_of_k(arr, k) -> int:
  n = 0
  for i in arr:
    n +=1
    if i == k:
      return n
  return -1    
    # Add your code here

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))