import sys
from collections import defaultdict

def parse_log_line(line: str) -> dict:
    """Парсить рядок лог-файлу та повертає словник."""
    try:
        parts = line.strip().split(None, 3)
        return {
            "date": parts[0],
            "time": parts[1],
            "level": parts[2].upper(),
            "message": parts[3] if len(parts) > 3 else ""
        }
    except IndexError:
        return {"date": "", "time": "", "level": "UNKNOWN", "message": line.strip()}


def load_logs(file_path: str) -> list:
    """Завантажує лог-файл та повертає список розпарсених записів."""
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    logs.append(parse_log_line(line))
    except FileNotFoundError:
        print(f"Помилка: файл '{file_path}' не знайдено.")
        sys.exit(1)
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        sys.exit(1)
    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """Фільтрує записи за заданим рівнем логування."""
    return [log for log in logs if log["level"] == level.upper()]


def count_logs_by_level(logs: list) -> dict:
    """Підраховує кількість записів для кожного рівня логування."""
    counts = defaultdict(int)
    for log in logs:
        counts[log["level"]] += 1
    return counts


def display_log_counts(counts: dict):
    """Форматує та виводить статистику за рівнями логування."""
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level, count in counts.items():
        print(f"{level:<15} | {count}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Використання: python task3_hw5_python.py "example.log" [рівень]')
        sys.exit(1)

    file_path = sys.argv[1]
    level = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level:
        filtered = filter_logs_by_level(logs, level)
        if filtered:
            print(f"\nДеталі логів для рівня '{level.upper()}':")
            for log in filtered:
                print(f"{log['date']} {log['time']} - {log['message']}")
        else:
            print(f"\nЗаписи для рівня '{level.upper()}' не знайдено.")

    