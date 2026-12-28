nums=[3,5,23,45,113,1]
largest=nums[0]
for num in nums:
    if largest<num:
        largest=num
print(f'Largest Number: {largest}')

#Filter Passing Test Cases
times=[222,400,322,110,105,108]
fast_times=[]
for element in times:
    if(element<300):
        fast_times.append(element)
print(fast_times)

#Remove the duplicates
bugs=["login", "cart", "login", "checkout", "cart", "search"]
unique_bugs=[]
for bug in bugs:
    if bug not in unique_bugs:
        unique_bugs.append(bug)
print(f'unique bugs : {unique_bugs}')