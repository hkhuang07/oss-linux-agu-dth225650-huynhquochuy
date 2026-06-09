import sys 

def Time(input1, input2):
    out = int(float(input1) * float(input2))
    return out

def main():
    if len(sys.argv) < 3:
        print("Error: You need enter 2 parameter")
        return

    a = sys.argv[1]
    b = sys.argv[2]

    product = Time(a, b)
    print(f"Product: {product}")

if __name__ == "__main__":
    main()
