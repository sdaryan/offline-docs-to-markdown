# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

حوّل المستندات والمجلدات المحلية إلى Markdown بترميز UTF-8 من خلال CMD في ويندوز. لا يتطلب التحويل خدمة سحابية.

![عرض متحرك لتشغيل البرنامج وتحويل PDF إلى Markdown](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

## التنزيل والتثبيت

1. في فرع GitHub الذي يحتوي على `START.bat` اختر **Code → Download ZIP**. استخرج جميع الملفات بحيث يكون `START.bat` مباشرة داخل `C:\OfflineDocs`. لا تشغّل البرنامج من الأرشيف.
2. ثبّت [Python لويندوز](https://www.python.org/downloads/windows/) بمعمارية 64 بت، من 3.10 إلى 3.14، مع pip والمشغّل. فعّل **Add Python to PATH**. اخرج من أي بيئة افتراضية وافتح نافذة CMD جديدة.
3. انقر مرتين على `START.bat`. يجرّب المشغّل `py -3` ثم `python` عند الحاجة. يتحقق البرنامج من المكتبات وإصدار MarkItDown 0.1.10 ويثبّت المتطلبات عبر الإنترنت باستخدام pip عند الحاجة، ثم يعيد التشغيل.

> [!IMPORTANT]
> لا يُنشأ مجلد `.venv`. تُثبّت الحزم على مستوى مفسّر Python المحدد فقط، وقد تتغير تبعيات برامج أخرى. لإتاحتها لجميع الحسابات يجب تثبيت Python لجميع مستخدمي ويندوز.

## تحويل الملفات

اسحب الملفات أو المجلدات إلى CMD عند ظهور الطلب واضغط Enter. أو الصق المسارات مفصولة بمسافات وضع كل مسار يحتوي على مسافات بين علامتي اقتباس مزدوجتين. يشمل البحث المجلدات الفرعية. للخروج اكتب `Q` ثم Enter.

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

تعتمد النسبة على فتح كل ملف وتحويله وحفظه، لا على عدد الصفحات. تُحتسب الملفات الفاشلة ضمن العناصر المعالجة. يُحفظ الناتج بجوار الأصل دون استبدال الملفات الموجودة.

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## التثبيت اليدوي وحل المشكلات

أوامر اختيارية في CMD. إذا لم يتوفر `py` فاستبدل `py -3` بـ `python`. استخدم المفسّر الظاهر عند بدء التشغيل. يحوّل الأمر الأخير مدخلين ثم ينتهي.

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

إذا رُفض الوصول، اطلب من المسؤول تنفيذ أمر التثبيت فقط للمفسّر نفسه. شغّل التحويل بصلاحيات عادية. إذا كان pip مفقودًا، استخدم `py -3 -m ensurepip --upgrade`. تحقق من الإنترنت عند فشل التنزيل.

> [!NOTE]
> استخدم ملفات محلية موثوقة فقط. يحتاج PDF الممسوح ضوئيًا إلى OCR خارجي. قد يتغير التنسيق والجداول. تقييد الشبكة أثناء التحويل لا يوفر بيئة معزولة.

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
