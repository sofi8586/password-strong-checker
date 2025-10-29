import random
import string
import re

def generate_strong_password(length=12):
    if length < 8:
        return None
    chars = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice("!@#$%^&*()_+-=")
    ]
    all_chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
    chars += random.choices(all_chars, k=length - 4)
    random.shuffle(chars)
    return ''.join(chars)

def check_password_strength(password):
    score = 0
    feedback = []
    
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Длина должна быть ≥8 символов")
    
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Добавьте строчные буквы")
    
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Добавьте заглавные буквы")
    
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Добавьте цифры")
    
    if re.search(r"[!@#$%^&*()_+\-=]", password):
        score += 1
    else:
        feedback.append("Добавьте спецсимволы")
    
    strength = ["Очень слабый", "Слабый", "Средний", "Хороший", "Отличный"][score-1 if score > 0 else 0]
    return strength, feedback

def main():
    print("Генератор и проверка стойкости паролей")
    print("1. Сгенерировать надёжный пароль")
    print("2. Проверить свой пароль")
    
    choice = input("Выберите действие (1 или 2): ").strip()
    
    if choice == "1":
        try:
            length = int(input("Длина пароля (8-50): "))
            password = generate_strong_password(length)
            if password:
                print(f"Сгенерированный пароль: {password}")
                strength, _ = check_password_strength(password)
                print(f"Стойкость: {strength}")
            else:
                print("Ошибка: длина должна быть ≥8")
        except ValueError:
            print("Введите число!")
    
    elif choice == "2":
        password = input("Введите пароль для проверки: ")
        if not password:
            print("Пароль не может быть пустым!")
            return
        strength, feedback = check_password_strength(password)
        print(f"Стойкость: {strength}")
        if feedback:
            print("Рекомендации:")
            for f in feedback:
                print(f"  - {f}")
    
    else:
        print("Неверный выбор.")

if __name__ == "__main__":
    main()
