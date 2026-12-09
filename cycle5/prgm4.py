import palin 

a = input("enter a string : ")
longest = ""

for i in range (len(a)):
	for  j in range(i+1,len(a)+1):
		sub = a[i:j]

	if(palin.palindrome(sub) and len(sub) > len(longest)):
		longest = sub

print("longest palindrome : ",longest)



