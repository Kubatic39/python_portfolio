
scores = [
88, 42, 95, 70, 63, 82, 55, 91, 74, 85,
38, 77, 90, 61, 89, 72, 59, 98, 45, 81,
67, 73, 88, 52, 94, 79, 100, 68, 83, 71
]
#challenge 2.1
print(f"Min: {min(scores)}  Max: {max(scores)}")
#challenge 2.2
print(sum(scores)/len(scores))
#challenge 2.3
scores.sort()
print(scores[0:3])
#challenge 2.4
print(scores)
temp_x=-1
for x in scores:
    if x<=95:
        x=x+5
    else:
        x=100
    temp_x+=1
    scores[temp_x]=x
print(scores)
