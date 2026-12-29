lenStr = lambda str : len(str) > 5

def main():
    num_list = ["Dog","Cat","Elephant","Tiger","Jiraffe"]
    ans = list(filter(lenStr,num_list))
    print(ans)

if __name__ == "__main__":
    main()