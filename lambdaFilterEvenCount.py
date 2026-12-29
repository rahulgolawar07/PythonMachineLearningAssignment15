chkEven = lambda num : num % 2 == 0

def main():
    num_list = [1,2,3,4,5,6,7,8,9,10]
    ans = len(list(filter(chkEven,num_list)))
    print(ans)

if __name__ == "__main__":
    main()