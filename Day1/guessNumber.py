import random

# 生成 1 到 100 之间的随机数
secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 4

print("欢迎来到猜数字游戏！我已经想好了一个 1 到 100 之间的数字，你可以开始猜啦。")

# while True:
#     try:
#         guess = int(input("请输入你的猜测: "))
#         attempts += 1
#         if guess < secret_number:
#             print("猜的数字太小了，再试一次。")
#         elif guess > secret_number:
#             print("猜的数字太大了，再试一次。")
#         else:
#             print(f"恭喜你，猜对了！你一共用了 {attempts} 次尝试。")
#             break
#     except ValueError:
#         print("输入无效，请输入一个整数。")

while True:
    try:
        guess = int(input("Please input your guess number: "))
        print(f"Attempts: {attempts}")
        if attempts < max_attempts:
            if guess < secret_number:
                print("Too small!")
            elif guess > secret_number:
                print("Too big!")
            else:
                print(f"Congratulation, you got it!!, total tries: {attempts}")
                break
        else:
            print("Exceed the maximum {%d} tries!!")
            break
    except ValueError:
        print("Invalid input! Please try again!")

    attempts += 1