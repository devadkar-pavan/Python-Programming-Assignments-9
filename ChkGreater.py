def chkgreater(no1, no2):
    if no1 > no2:
        print(no1, "is greater number")
    else:
        print(no2, "is greater number")

def main():
    a = int(input("enter first number:"))
    b = int(input("enter second number:"))
    chkgreater(a, b)

if __name__ == "__main__":
    main()   