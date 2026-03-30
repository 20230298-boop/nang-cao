import os
from generator import generate_code
from github_push import push_to_github

text = """Bài 4: Viết chương trình nhập một số nguyên dương và kiểm tra xem số đó có chia hết cho 2 hoặc cho 3 hoặc cả hai hay không?
Bài 5: Viết chương trình giải phương trình bậc 2: a*x*x + b*x + c = 0."""

os.makedirs("output", exist_ok=True)

files = generate_code(text)

for filename, code in files.items():
    with open(f"output/{filename}", "w", encoding="utf-8") as f:
        f.write(code)

print("Đã tạo file xong!")

push_to_github()