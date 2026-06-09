import sys

def Minus(input1, input2):
    output = int(float(input1) - float(input2))
    return output

def main():
    if len(sys.argv) < 3:
        print("Error: You need enter 2 parameter")
        return

    a = sys.argv[1]
    b = sys.argv[2]

    difference = Minus(a, b)
    print(f"Difference: {difference}")

if __name__ == "__main__":
    main()
