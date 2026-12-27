text="Programming is a piece of cake"
count=0
for ch in text.lower() :
    if ch in "aeiou" :
        count+=1
print(f'Total Vowel Count : {count}')

