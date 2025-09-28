import random
import string

def generate_password(length=12, include_symbols=True):
    chars = string.ascii_letters + string.digits
    if include_symbols:
        chars += string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def main():
    try:
        length = int(input("密码长度: "))
        symbols = input("包含符号? (y/n): ").lower() == 'y'
        pwd = generate_password(length, symbols)
        print(f"生成的密码: {pwd}")
    except ValueError:
        print("长度必须是整数")

main()
