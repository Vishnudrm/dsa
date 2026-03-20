def rm_duplicates(arr):
	arr.sort()
	result=[arr[0]]
	for i in range(1,len(arr)):
		if arr[i]!=arr[i-1]:
			result.append(arr[i])	
	return (len(result),result)
def main():
	arr=list(map(int,input("enter the integers").split()))
	result=rm_duplicates(arr)
	print("result",result)
main()
