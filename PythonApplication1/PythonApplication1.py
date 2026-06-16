
def prime_generator(limit):
    for num in range(2, limit + 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num


def sum_of_first_n_primes(n):
    total = 0
    count = 0
    for prime in prime_generator(10000):
        total += prime
        count += 1
        if count == n:
            break
    return total


def armstrong_numbers(start, end):
    for num in range(start, end + 1):
        digits = str(num)
        power = len(digits)
        total = sum(int(d) ** power for d in digits)
        if total == num:
            yield num


print("=== Прості числа ===")
n = int(input("Введіть кількість перших простих чисел для суми: "))
result = sum_of_first_n_primes(n)
print(f"Сума перших {n} простих чисел: {result}")

print()
print("=== Числа Армстронга ===")
start = int(input("Введіть початок діапазону: "))
end = int(input("Введіть кінець діапазону: "))
armstrong = list(armstrong_numbers(start, end))
print(f"Числа Армстронга від {start} до {end}: {armstrong}")