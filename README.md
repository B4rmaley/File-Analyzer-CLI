# File Analyzer CLI

CLI-утилита на Python: рекурсивно обходит папку, считает количество файлов,
суммарный размер и выводит топ-5 расширений.

## Запуск через Docker
```bash
docker build -t file-analyzer .
docker run --rm -v "$(pwd):/data" file-analyzer /data