#!/usr/bin/python
def addTwo(a,b):
	return a + b
	
def divide(a, b):
    thuong = (1.0 * a) / b
    so_du = a % b
    return thuong, so_du	
	
y = int(input('y = '))
x = int(input('x = '))
z = addTwo(x,y)
print("z =",z)
p, q = divide(x, y)
print(f"p = {p} , q = {q}")

