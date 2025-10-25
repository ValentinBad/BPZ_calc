import random

def is_prime(n, tests=5):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    for _ in range(tests):
        a = random.randint(2, n - 2)
        if pow(a, n - 1, n) != 1:
            return False
    return True


def generate_prime(A):
    candidates = list(range(2, A + 1))
    random.shuffle(candidates)
    for num in candidates:
        if is_prime(num):
            return num
    return None


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def are_coprime(a, b):
    return gcd(a, b) == 1


def euler_phi(n):
    result = n
    i = 2
    while i * i <= n:
        if n % i == 0:
            while n % i == 0:
                n //= i
            result -= result // i
        i += 1
    if n > 1:
        result -= result // n
    return result


def mod_inverse(a, p):
    if gcd(a, p) != 1:
        return None  # зворотний елемент не існує
    return pow(a, p - 2, p)  # a^(phi(p)-1) mod p, phi(p)=p-1 якщо p просте


def main():
    while True:
        print("\n=== Калькулятор для ЛР: прості числа, НОД, Функція Ейлера, зворотні елементи ===")
        print("1. Перевірка простоти числа")
        print("2. Генерація простого числа ≤ A")
        print("3. НОД двох чисел")
        print("4. Перевірка взаємної простоти")
        print("5. Функція Ейлера φ(n)")
        print("6. Зворотний елемент a^-1 в G(p,*)")
        print("0. Вихід")
        choice = input("Виберіть дію: ")

        if choice == '1':
            n = int(input("Введіть число для перевірки простоти: "))
            print(f"{n} просте? -> {is_prime(n)}")

        elif choice == '2':
            A = int(input("Введіть верхню границю A: "))
            prime = generate_prime(A)
            if prime:
                print(f"Згенероване просте число ≤ {A}: {prime}")
            else:
                print(f"Не вдалося знайти просте число ≤ {A}")

        elif choice == '3':
            a = int(input("Введіть число a: "))
            b = int(input("Введіть число b: "))
            print(f"НОД({a}, {b}) = {gcd(a, b)}")

        elif choice == '4':
            a = int(input("Введіть число a: "))
            b = int(input("Введіть число b: "))
            print(f"{a} і {b} взаємно прості? -> {are_coprime(a, b)}")

        elif choice == '5':
            n = int(input("Введіть число n для φ(n): "))
            print(f"φ({n}) = {euler_phi(n)}")

        elif choice == '6':
            p = int(input("Введіть модуль групи p (просте число): "))
            a = int(input("Введіть число a: "))
            inverse = mod_inverse(a, p)
            if inverse is not None:
                print(f"Зворотний елемент a^-1 ≡ {inverse} (mod {p})")
                print(f"Перевірка: (a * a^-1) mod p = {(a * inverse) % p}")
            else:
                print(f"Зворотний елемент для {a} по модулю {p} не існує")

        elif choice == '0':
            break

        else:
            print("Невірний вибір, спробуйте ще раз.")


if __name__ == "__main__":
    main()
