import re

def generate_code(problem_text):
    problems = re.split(r'Bài\s+\d+:', problem_text)[1:]
    numbers = re.findall(r'Bài\s+(\d+):', problem_text)

    results = {}

    for i, content in enumerate(problems):
        num = numbers[i]
        content = content.strip().lower()

        if "chia hết cho 2" in content:
            code = f"""# Bai {num}
n = int(input("Nhap so nguyen duong: "))

if n % 2 == 0 and n % 3 == 0:
    print("Chia het cho ca 2 va 3")
elif n % 2 == 0:
    print("Chia het cho 2")
elif n % 3 == 0:
    print("Chia het cho 3")
else:
    print("Khong chia het cho 2 va 3")
"""

        elif "phuong trinh bac 2" in content or "bậc 2" in content:
            code = f"""# Bai {num}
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
"""
        else:
            code = f"# Bai {num}\nprint('Chua ho tro dang bai nay')"

        results[f"Bai{num}.py"] = code

    return results