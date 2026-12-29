from functools import reduce


product = lambda num1,num2 : num1 * num2

def main():
    num_list = [1,2,3,4,5]
    ans = reduce(product,num_list)
    print(ans)

if __name__ == "__main__":
    main()