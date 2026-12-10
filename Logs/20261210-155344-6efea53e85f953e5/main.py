def sum_scores_by_course(course,score):
  score = int(score)
  if course not in dict:
    dict[course] = score
  else:
    dict[course] += score
  return dict  
k = int(input())
dict = {}
for i in range(k):
  course,score = input().split()
  sum_scores_by_course(course,score)
for i in dict:
  print(i, dict[i])
  
  
  
  
  