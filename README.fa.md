# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

فایل‌ها و پوشه‌های محلی را در CMD ویندوز به Markdown با کدگذاری UTF-8 تبدیل کنید. تبدیل به سرویس ابری نیاز ندارد.

![نمایش متحرک اجرای برنامه و تبدیل PDF به مارک‌داون](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

## دانلود و نصب

1. در شاخه‌ای از گیت‌هاب که `START.bat` دارد، **Code → Download ZIP** را انتخاب کنید. همهٔ فایل‌ها را استخراج کنید تا `START.bat` مستقیماً در `C:\OfflineDocs` باشد. برنامه را از داخل ZIP اجرا نکنید.
2. [پایتون ویندوز](https://www.python.org/downloads/windows/) نسخهٔ ۶۴ بیتی ۳٫۱۰ تا ۳٫۱۴ را همراه pip و Launcher نصب کنید. گزینهٔ **Add Python to PATH** را فعال کنید. از محیط مجازی خارج شوید و پنجرهٔ جدید CMD باز کنید.
3. روی `START.bat` دوبار کلیک کنید. ابتدا `py -3` و سپس در صورت نیاز `python` بررسی می‌شود. برنامه هنگام شروع، کتابخانه‌ها و نسخهٔ ۰٫۱٫۱۰ ابزار MarkItDown را بررسی می‌کند. در صورت نیاز، بسته‌ها را با pip از اینترنت نصب می‌کند و دوباره اجرا می‌شود.

> [!IMPORTANT]
> پوشهٔ `.venv` ساخته نمی‌شود. نصب سراسری فقط برای همان مفسر پایتون است، نه همهٔ نسخه‌ها. ممکن است وابستگی برنامه‌های دیگر تغییر کند. برای دسترسی همهٔ حساب‌های ویندوز، پایتون باید برای همهٔ کاربران نصب شده باشد.

## تبدیل فایل‌ها

وقتی پیام ورودی ظاهر شد، فایل‌ها یا پوشه‌ها را داخل CMD بکشید و Enter بزنید. می‌توانید مسیرها را با فاصله از هم وارد کنید؛ هر مسیر دارای فاصله را داخل گیومهٔ انگلیسی بگذارید. زیرپوشه‌ها نیز بررسی می‌شوند. برای خروج `Q` و Enter بزنید.

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

درصد پیشرفت بر اساس سه مرحلهٔ باز کردن، تبدیل و ذخیرهٔ هر فایل است، نه تعداد صفحات. فایل ناموفق هم پردازش‌شده محسوب می‌شود. خروجی کنار فایل اصلی ذخیره می‌شود و هیچ خروجی قبلی بازنویسی نمی‌شود.

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## نصب دستی و رفع اشکال

دستورهای اختیاری برای CMD در ادامه آمده‌اند. اگر `py` ندارید، به جای `py -3` از `python` استفاده کنید. مفسر باید همان مفسری باشد که برنامه هنگام شروع نشان می‌دهد. دستور آخر دو ورودی را تبدیل می‌کند و خارج می‌شود.

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

اگر خطای دسترسی گرفتید، از مدیر سیستم بخواهید فقط دستور نصب را برای همان مفسر اجرا کند. تبدیل را با دسترسی عادی انجام دهید. در نبود pip از `py -3 -m ensurepip --upgrade` استفاده کنید. اگر دانلود ناموفق بود اتصال اینترنت را بررسی کنید.

> [!NOTE]
> فقط فایل‌های محلی مورد اعتماد را وارد کنید. PDF اسکن‌شده به OCR جداگانه نیاز دارد. ظاهر جدول‌ها و صفحه‌بندی ممکن است تغییر کند. محدودیت شبکه هنگام تبدیل جایگزین محیط امن نیست.

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
