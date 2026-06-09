import sys

def add(input1, input2):
    return int(float(input1) + float(input2))

def sub(input1, input2):
    return int(float(input1) - float(input2))
   
def mul(input1, input2):
    return int(float(input1) * float(input2))

def div(input1, input2):
    if b == 0: raise ValueError("Cannot divide by zero")
    quotient = int(float(input1) / float(input2))
    remainder = int(float(input1) % float(input2))
    return quotient, remainder

def main():

    if len(sys.argv) != 3:
        print(f"Usage: python3 {sys.argv[0]} <number1> <number2>")
        print("Example: python3 script.py 10 3")
        return

    try:
        a = sys.argv[1]
        b = sys.argv[2]

        print(f"--- Processing: {a} and {b} ---")
        total= add(a,b)
        difference= sub(a,b)
        product= mul(a,b)
        quotient, remainder = div(a, b)
        print(f"=== Result === \nTotal: {total} \nDifference:{difference} \nProduct:{product}   \nQuotient: {quotient}, Remainder: {remainder}")

    except ValueError:
        print("Error: Invalid input! Please enter numeric values (e.g., 10 or 5.5).")
    
    except ZeroDivisionError:
        print("Error: Cannot divide by zero! Please provide a divisor other than 0.")
    
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        
    finally:
        print("--- Execution Finished ---")

if __name__ == "__main__":
    main()
