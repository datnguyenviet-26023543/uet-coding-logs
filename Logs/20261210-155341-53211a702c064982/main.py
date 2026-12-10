n = list(map(int,input().split()))
dem = 0
for i in range (1,len(n)-1):
  if n[i-1] < n[i] > n[i+1]:
    dem +=n[i]
print(dem)    