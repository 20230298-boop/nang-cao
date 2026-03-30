# Bai 5
import math

a = float(input("Nhap a: "))
b = float(input("Nhap b: "))
c = float(input("Nhap c: "))

delta = b*b - 4*a*c

if delta < 0:
    print("Phuong trinh vo nghiem")
elif delta == 0:
    x = -b / (2*a)
    print("Nghiem kep:", x)
else:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    print("2 nghiem:", x1, x2)
