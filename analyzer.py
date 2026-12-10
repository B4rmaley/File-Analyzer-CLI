import os
import sys
from collections import Counter

def analyze(path: str) -> None:
    if not os.path.exists(path):
        print(f"Путь не найден: {path}")
        sys.exit(1)

    files = []
    for root, dirs, filenames in os.walk(path):
        for name in filenames:
            files.append(os.path.join(root, name))

    if not files:
        print("Файлов не найдено.")
        return

    total_size = sum(os.path.getsize(f) for f in files)
    extensions = Counter(os.path.splitext(f)[1].lower() or "(без расширения)" for f in files)

    print(f"Проанализировано файлов: {len(files)}")
    print(f"Общий размер: {total_size / 1024:.1f} KB")
    print("Топ расширений:")
    for ext, count in extensions.most_common(5):
        print(f"  {ext}: {count}")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    analyze(target)