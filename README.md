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


## Format guide: which file should I choose?

These fictional examples illustrate what to look for in the output; they are not test results. The `.md` file takes the input filename without its extension.

| Example input → output | Useful content | What to check |
| --- | --- | --- |
| `handbook.pdf` → `handbook.md` | Search the text of a policy without copying each page. | Try selecting a sentence in the PDF first. Image-only pages need OCR; check the reading order of columns. |
| `minutes.docx` → `minutes.md` | Reuse meeting headings, action lists and a table of owners. | Compare the table to the original, especially merged cells. Old `.doc` is not accepted. |
| `training.pptx` → `training.md` | Read one section per slide, with text and tables. | Pictures and speaker notes are omitted. Check multi-column slides; chart values are tabulated only when matched to labels. |
| `budget.xlsx` → `budget.md` | Read the Income and Expenses sheets as tables. | Markdown is a snapshot, not a calculator. Keep the workbook to change formulas. |
| `stock-archive.xls` → `stock-archive.md` | Extract an old inventory sheet without resaving it as XLSX. | Compare identifiers and quantities; display formatting is not a reliable part of the data. |
| `orders.csv` → `orders.md` | Read order IDs and quantities in rows and columns. | Check that fields containing commas are correctly quoted in the source. |
| `faq.html` → `faq.md` | Turn a saved FAQ into headings, links and answers. | Select a local file, not a web address. Content loaded only by a script may be absent. |
| `manual.htm` → `manual.md` | Extract the text of an older, locally saved help page. | `.htm` is another HTML extension; the browser's visual design is not reproduced. |
| `notes.txt` → `notes.md` | Put plain meeting notes in the same workflow as other documents. | Plain lines remain text; do not expect a summary or newly invented headings. |
| `field-guide.epub` → `field-guide.md` | Search chapter text in a single document. | Compare chapter order; reader-specific pagination will not carry over. |
| `analysis.ipynb` → `analysis.md` | Read notebook explanations followed by code blocks without running a kernel. | The converter reads cell source; do not rely on saved plots or cell outputs. |

## Download and first run on Windows x64

1. Open the project's [Releases page](https://github.com/sdaryan/offline-docs-to-markdown/releases), select **v3**, and expand **Assets**. Download `MarkItDown-Offline-Win64-v3.zip`, **not** GitHub's automatically generated **Source code (zip)**. If the named asset is missing, the portable build is not available there yet.
2. In File Explorer, right-click the downloaded ZIP, choose **Extract All**, and open the extracted folder. Find `Convert.exe` and its sibling `runtime` folder. Do not run the program inside the ZIP or copy just the executable. To use it on a disconnected machine, transfer the whole package using your approved process.
3. For a first run, save a harmless text file as `hello.txt` in a writable local folder. Double-click `Convert.exe`, browse to `hello.txt`, select it and click **Open**. Alternatively, drag one document from File Explorer onto `Convert.exe`. There is no upload button or URL field.
4. Wait for the completion dialog. It displays the **full output path**, not a preview. For example, `C:\Docs\hello.txt` produces `C:\Docs\hello.md`, even if the program lives elsewhere. Open it with **Open with → Notepad** for plain text, or use a Markdown viewer for formatted tables and headings.
5. Select another document by launching the program again. Existing output is not overwritten: the next run creates `hello (1).md`, then `hello (2).md`.

**If conversion fails:** If `Convert.exe` is missing, check which ZIP you downloaded. If `runtime` is missing, extract the entire release again. For a write error, move a copy of the input to a writable local folder. For an empty PDF result, check whether the page is an image. Changing a file's extension does not convert its contents. If Windows blocks execution, follow your organization's security procedures rather than disabling protection.

## Privacy and feedback

Local conversion avoids disclosing documents to an online converter. The launcher accepts local files, disables MarkItDown plugins and blocks common network and process-launch operations during conversion. These measures are not a sandbox or a guarantee that an untrusted document is safe. Use trusted inputs, keep Windows protection enabled and avoid cloud-synced folders when the output must stay on the device. The `.md` contains readable text; protect it like the original.

**Help improve the next release:** [Report a conversion or startup problem](https://github.com/sdaryan/offline-docs-to-markdown/issues). Include the release, Windows version, input extension, expected result and actual result. For example: “In an XLSX inventory sheet, column B loses the leading zero in an item ID.” A tiny invented example is preferable to a private document. The PPTX path was tested on a real presentation; the packaged Windows executable was not run in the packaging environment.

## Where the code comes from

The conversion engine is **[Microsoft MarkItDown](https://github.com/microsoft/markitdown)**. The Windows bundle includes the [unchanged upstream engine at this revision](https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown). This project adds [`launcher.py`](launcher.py) for local file selection and [`runtime/clean_pptx.py`](runtime/clean_pptx.py) for PowerPoint reading order and formatting. These two scripts are project-specific, not Microsoft scripts. This is not an official Microsoft release.

## License and feedback

This project is open source. **Personal use is welcome**. The project's own code, documentation and illustration use the [MIT License](LICENSE). MarkItDown retains its [Microsoft license notice](LICENSE-MarkItDown.txt); bundled third-party components retain their respective licenses.

Could a slide read better? Is a file type missing? [Open an issue](https://github.com/sdaryan/offline-docs-to-markdown/issues) with the input format, expected result and actual result. A small anonymized example helps; please do not upload confidential documents. Code and documentation improvements are welcome via pull request.
