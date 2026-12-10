n = input().split()
k = int(input())
x = {}
for i in range(0,len(n),2):
  if int(n[i+1]) > k:
    x[n[i]] = int(n[i+1])
print(x)  