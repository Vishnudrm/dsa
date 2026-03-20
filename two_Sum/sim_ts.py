def two_sum(arr,tar):
	for i in range (0,len(arr)-1):
		for j in range (1,len(arr)):
			if arr[i]+arr[j]==tar:
				return [i,j]
def main():
	arr=[]
	arr=list(map(int,input("enter the numbers ").split()))
	print("the entered numbers are",arr)
	tar=int(input("enter the target sum"))
	res=two_sum(arr,tar)
	print(res)
main()
