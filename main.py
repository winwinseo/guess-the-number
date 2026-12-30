import random

def play():
    secret = random.randint(1, 100)
    attempts = 0
    print("Я загадал число от 1 до 100.")
    while True:
        answer = input("Ваш вариант: ").strip()
        if not answer.isdecimal():
            print("Введите целое число.")
            continue
        attempts += 1
        guess = int(answer)
        if guess == secret:
            print(f"Верно! Попыток: {attempts}")
            break
        print("Больше" if guess < secret else "Меньше")

if __name__ == "__main__":
    play()
