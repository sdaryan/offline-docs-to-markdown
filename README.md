# Offline Docs to Markdown

[🇬🇧 English](README.md) · [🇮🇷 فارسی](README.fa.md) · [🇸🇦 العربية](README.ar.md) · [🇹🇷 Türkçe](README.tr.md) · [🇦🇲 Հայերեն](README.hy.md) · [🇷🇺 Русский](README.ru.md) · [🇪🇸 Español](README.es.md) · [🇵🇹 Português](README.pt.md)

[Windows downloads](https://github.com/sdaryan/offline-docs-to-markdown/releases)

![Illustration: a PDF, a presentation and a spreadsheet become one Markdown document on a local PC](assets/offline-docs.png)

Turn a local document into readable UTF-8 Markdown on Windows x64. The portable package includes Python and the required libraries and model: no Python installation, cloud account or internet connection is needed for conversion.

## Use cases

Convert documents on an offline workstation when security rules require files to stay on the device. Conversion does not upload the source or the result.

For text-based work in Claude, Gemini, Codex, Grok or DeepSeek, try converting a text PDF to Markdown first. Review the result and send only the sections your question needs. This can reduce input tokens and save credits; the savings depend on the document and how the service processes and bills for attachments. Keep the original if your question depends on diagrams or page layout. Sharing any output with a cloud service is a separate decision.

## What it converts

| Input | What to expect |
| --- | --- |
| PDF | Extractable text. Scanned pages need OCR, which is not included. |
| Word (`.docx`) | Document text, headings and tables. |
| PowerPoint (`.pptx`) | Numbered slide sections, text and tables. Pictures and speaker notes are omitted. The formatter suppresses repeated footers and groups matching chart labels and values when it can verify them. |
| Excel (`.xlsx`, `.xls`) and CSV | Spreadsheet or delimited data as text or tables, not an interactive workbook. |
| Local HTML (`.html`, `.htm`) and EPUB | Readable text and document structure rather than the original page layout. |
| Plain text (`.txt`) and Jupyter notebooks (`.ipynb`) | Text and notebook content. Notebook code is not executed. |

## How to use it

1. Download `MarkItDown-Offline-Win64-v3.zip` from **Releases** and choose **Extract All**. Keep `Convert.exe` beside the `runtime` folder.
2. Double-click `Convert.exe`. In the file picker, browse to one local document, select it and click **Open**. Alternatively, drop one document onto `Convert.exe`.
3. When conversion finishes, a dialog shows the full path of the saved file, not a preview. Open that `.md` file in a text editor from the folder containing the original. For example, `report.pptx` produces `report.md`. If it already exists, the program creates `report (1).md` instead. The input folder must be writable.

Markdown preserves content, not pixel-perfect layout. Check reading order on slides with overlapping shapes or several columns. The PPTX conversion path was tested on a real presentation; the Windows executable was not run in the packaging environment.

## Where the code comes from

The conversion engine is **[Microsoft MarkItDown](https://github.com/microsoft/markitdown)**. The Windows bundle includes the [unchanged upstream engine at this revision](https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown). This project adds [`launcher.py`](launcher.py) for local file selection and [`runtime/clean_pptx.py`](runtime/clean_pptx.py) for PowerPoint reading order and formatting. These two scripts are project-specific, not Microsoft scripts. This is not an official Microsoft release.

## License and feedback

This project is open source. **Personal use is welcome**. The project's own code, documentation and illustration use the [MIT License](LICENSE). MarkItDown retains its [Microsoft license notice](LICENSE-MarkItDown.txt); bundled third-party components retain their respective licenses.

Could a slide read better? Is a file type missing? [Open an issue](https://github.com/sdaryan/offline-docs-to-markdown/issues) with the input format, expected result and actual result. A small anonymized example helps; please do not upload confidential documents. Code and documentation improvements are welcome via pull request.
