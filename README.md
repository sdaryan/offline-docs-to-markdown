# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

Convert local documents and folders to UTF-8 Markdown in Windows CMD. No cloud service is needed for conversion.

![Animated demo: run START.bat, drop a PDF and save Markdown](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

**Rich console** · The animation illustrates the workflow. Actual colors and spacing depend on your terminal. For best results, use CMD in Windows Terminal with a dark theme and at least 80 columns.

## Download and install

1. On the GitHub branch containing `START.bat`, select **Code → Download ZIP**. Extract everything to `C:\OfflineDocs` so that `START.bat` is directly inside it. Do not run from the ZIP.
2. Install 64-bit [Python for Windows](https://www.python.org/downloads/windows/) 3.10–3.14 with pip and the launcher. Enable **Add Python to PATH**. Close any virtual environment and open a new CMD window.
3. Double-click `START.bat`. It tries `py -3`, then `python`. At startup the app checks imports and MarkItDown 0.1.10. If needed it uses pip to install dependencies online, then restarts.

> [!IMPORTANT]
> No `.venv` is created. Packages are shared by programs using the selected Python installation, not all Python versions. This may change existing dependencies. For all Windows accounts, use an all-users Python installation.

## Convert files

At the prompt, drag files or folders into CMD and press Enter. Alternatively paste paths separated by spaces, quoting each path with spaces. Subfolders are included. Enter `Q` to quit.

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

The percentage tracks opening, converting and saving across the batch, not pages. Failed items count as processed. Output is saved beside the original; existing files are never overwritten.

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## Manual installation and troubleshooting

Optional commands for CMD. If `py` is unavailable, replace `py -3` with `python`. Use the same interpreter shown at startup. The last command converts two inputs and exits.

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

If access is denied, ask an administrator to run only the installation command for the same Python. Run conversions without elevation. If pip is missing, use `py -3 -m ensurepip --upgrade`. Check internet access if downloads fail.

> [!NOTE]
> Only trusted local files. Scanned PDFs need separate OCR. Tables and layout may change. Network restrictions during conversion are not a sandbox.

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
