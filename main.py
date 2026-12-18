"""Проверить знания с помощью карточек из CSV."""

import argparse
import csv
import random
from pathlib import Path


def read_cards(path: Path) -> list[tuple[str, str]]:
    cards = []
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not {"question", "answer"}.issubset(reader.fieldnames or []):
            raise ValueError("В CSV нужны столбцы question и answer.")
        for row in reader:
            question = (row["question"] or "").strip()
            answer = (row["answer"] or "").strip()
            if not question or not answer:
                raise ValueError(f"Строка {reader.line_num}: заполните вопрос и ответ.")
            cards.append((question, answer))
    if not cards:
        raise ValueError("В файле нет карточек.")
    return cards


def main() -> None:
    parser = argparse.ArgumentParser(description="Учебные карточки из CSV")
    parser.add_argument("file", type=Path, metavar="ФАЙЛ")
    args = parser.parse_args()

    try:
        cards = read_cards(args.file)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"Не удалось загрузить карточки: {exc}\n")

    random.shuffle(cards)
    score = 0
    for question, expected in cards:
        print(question)
        answer = input("Ответ: ").strip()
        if answer.casefold() == expected.casefold():
            score += 1
            print("Верно!")
        else:
            print(f"Правильный ответ: {expected}")
    print(f"Результат: {score} из {len(cards)}.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nПроверка завершена.")
