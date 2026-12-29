isDivisible = lambda num : True if (num % 5 == 0) and (num % 3 == 0) else False

def main():
    num_list = [1,2,3,4,5,6,7,8,9,10,15]
    ans = list(filter(isDivisible,num_list))
    print(ans)

if __name__ == "__main__":
    main()