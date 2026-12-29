from functools import reduce


maxNum = lambda num1,num2 : num1 if num1 > num2 else num2

def main():
    num_list = [1,2,3,4,5,6,7,8,9,10]
    ans = reduce(maxNum,num_list)
    print(ans)

if __name__ == "__main__":
    main()