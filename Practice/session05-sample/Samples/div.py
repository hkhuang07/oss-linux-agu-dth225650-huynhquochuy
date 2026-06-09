import sys

def Div(input1, input2):
    quotient = int(float(input1) / float(input2))
    remainder = int(float(input1) % float(input2))
    return quotient, remainder

def main():
    if len(sys.argv) < 3:
        print("Error: You need enter 2 parameter")
        return

    a = sys.argv[1]
    b = sys.argv[2]

    quotient,remainder = Div(a, b)
    print(f"Quotient: {quotient} \nRemainder: {remainder}")

if __name__ == "__main__":
    main()
