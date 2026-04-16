import json
import os
from datetime import datetime

def load_questions(filename="questions.json"):
    """Загружает список вопросов из JSON-файла."""
    if not os.path.exists(filename):
        print(f"Ошибка: Файл {filename} не найден.")
        return []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            questions = json.load(f)
        return questions
    except json.JSONDecodeError:
        print(f"Ошибка: Файл {filename} поврежден или имеет неверный формат.")
        return []

def save_report(username, score, total, filename="results.txt"):
    """Сохраняет отчет о прохождении викторины в текстовый файл."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    percentage = (score / total) * 100 if total > 0 else 0
    report_line = f"{timestamp} | Участник: {username} | Результат: {score}/{total} ({percentage:.1f}%)\n"
    
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(report_line)
    print(f"Отчет сохранен в файл: {filename}")

def run_quiz(questions):
    """Основная логика проведения викторины."""
    if not questions:
        print("Нет доступных вопросов. Проверьте файл questions.json")
        return

    username = input("Введите ваше имя: ").strip()
    if not username:
        username = "Гость"

    print(f"\nДобро пожаловать, {username}! Начинаем викторину по истории.\n")
    print("-" * 40)

    score = 0
    total_questions = len(questions)

    for i, q in enumerate(questions, 1):
        print(f"\nВопрос {i}/{total_questions}: {q['question']}")
        for idx, option in enumerate(q['options'], 1):
            print(f"  {idx}. {option}")

        # Обработка ввода пользователя с проверкой
        while True:
            try:
                answer = int(input("Ваш ответ (введите номер варианта): "))
                if 1 <= answer <= len(q['options']):
                    break
                else:
                    print(f"Пожалуйста, введите число от 1 до {len(q['options'])}.")
            except ValueError:
                print("Некорректный ввод. Пожалуйста, введите число.")

        if q['options'][answer - 1] == q['correct']:
            print("Верно!")
            score += 1
        else:
            print(f"Неверно. Правильный ответ: {q['correct']}")

    print("\n" + "=" * 40)
    print(f"ВИКТОРИНА ЗАВЕРШЕНА!")
    print(f"Ваш результат: {score} из {total_questions}")
    print(f"Процент правильных ответов: {(score / total_questions) * 100:.1f}%")
    print("=" * 40)

    # Сохраняем результат в файл
    save_report(username, score, total_questions)

def main():
    """Точка входа в программу."""
    print("=== Конструктор исторических викторин (EduQuizMaker) ===")
    questions = load_questions()
    run_quiz(questions)

if __name__ == "__main__":
    main()