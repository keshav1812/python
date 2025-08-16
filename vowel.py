i = input("enter a sentence: ")
vowel = "aeiouAEIOU"
count = 0
for j in i:
    if j in vowel:
        count += 1
print ("there are",count,"in your in sentence")