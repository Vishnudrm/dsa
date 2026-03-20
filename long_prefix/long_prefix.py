def long_prefix(strs):
	result=""
	strs.sort()
	first=strs[0]
	second=strs[-1]
	l1=min(len(first),len(second))
	for i in range (0,l1):
		if first[i]==second[i]:
			result+=first[i]
	return result
def main():
	strs=[]
	strs=input("enter the strings").split()
	print(strs)
	result=long_prefix(strs)
	print("result",result)
main()
