# Лабораторна робота: Hacking at RobberCity (CodinGame)
# Виконав: Войцещук Вячеслав РЕ-61мп

import sys

# Перехоплені повідомлення (протокол «три замки»):
#   message1 = M ^ K1          (Аліса -> Боб)
#   message2 = M ^ K1 ^ K2     (Боб -> Аліса)
#   message3 = M ^ K2          (Аліса -> Боб)
# XOR комутативний, X ^ X = 0, тому
#   message1 ^ message2 ^ message3 = M ^ (K1^K1) ^ (K2^K2) ^ M ^ M = M


def crack(m1, m2, m3):
    """Ксоримо три перехоплені повідомлення побайтово і отримуємо відкритий текст."""
    b1, b2, b3 = bytes.fromhex(m1), bytes.fromhex(m2), bytes.fromhex(m3)
    plain = bytes(x ^ y ^ z for x, y, z in zip(b1, b2, b3))
    return plain.decode('ascii')


if __name__ == '__main__':
    # При ручному запуску підказуємо, що треба ввести (на CodinGame не виводиться)
    if sys.stdin.isatty():
        print('Введіть 3 перехоплені повідомлення (hex), кожне з нового рядка:', file=sys.stderr)
    message1 = input().strip()
    message2 = input().strip()
    message3 = input().strip()
    print(crack(message1, message2, message3))
