def two_sum(arr,tar):
	seen={}
	for i in range (len(arr)):
		compl=tar-arr[i]
		if compl in seen:
			return [seen[compl],i]
		seen[arr[i]]=i
def main():
	arr=[]
	arr=list(map(int,input("enter the numbers ").split()))
	print("the entered numbers are",arr)
	tar=int(input("enter the target sum"))
	res=two_sum(arr,tar)
	print(res)
main()


