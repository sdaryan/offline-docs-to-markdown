# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

Преобразуйте локальные документы и папки в Markdown UTF-8 через CMD в Windows без облачных сервисов.

![Анимация запуска и преобразования PDF в Markdown](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

## Скачивание и установка

1. В ветке GitHub с файлом `START.bat` выберите **Code → Download ZIP**. Распакуйте весь архив так, чтобы `START.bat` находился непосредственно в `C:\OfflineDocs`. Не запускайте из ZIP.
2. Установите 64-разрядный [Python для Windows](https://www.python.org/downloads/windows/) версии 3.10–3.14 с pip и средством запуска. Отметьте **Add Python to PATH**. Выйдите из виртуальной среды и откройте новое окно CMD.
3. Дважды щёлкните `START.bat`. Сначала проверяется `py -3`, затем при необходимости `python`. Программа проверяет библиотеки и MarkItDown 0.1.10. При необходимости pip устанавливает зависимости через интернет, после чего программа перезапускается.

> [!IMPORTANT]
> Папка `.venv` не создаётся. Пакеты общие для выбранного интерпретатора, а не всех версий Python. Зависимости других программ могут измениться. Для доступа из всех учётных записей установите Python для всех пользователей.

## Преобразование

Перетащите файлы или папки в CMD и нажмите Enter. Можно вставить пути через пробел, заключив каждый путь с пробелами в двойные кавычки. Вложенные папки тоже обрабатываются. Для выхода введите `Q` и нажмите Enter.

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

Процент отражает открытие, преобразование и сохранение файлов, а не число страниц. Файлы с ошибками учитываются как обработанные. Результат сохраняется рядом с исходником без перезаписи.

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## Ручная установка и решение проблем

Необязательные команды CMD. Если нет `py`, замените `py -3` на `python`. Используйте интерпретатор, указанный при запуске. Последняя команда обрабатывает два входных пути и завершает работу.

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

Если доступ запрещён, попросите администратора выполнить только команду установки для того же интерпретатора. Запускайте преобразование без повышения прав. Если нет pip, выполните `py -3 -m ensurepip --upgrade`. При ошибке загрузки проверьте интернет.

> [!NOTE]
> Используйте только доверенные локальные файлы. Для сканированных PDF нужен отдельный OCR. Таблицы и вёрстка могут измениться. Сетевые ограничения не обеспечивают полной изоляции.

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
