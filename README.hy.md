# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

Windows-ի CMD-ում տեղական փաստաթղթերն ու պանակները փոխարկեք UTF-8 Markdown ձևաչափի՝ առանց ամպային ծառայության։

![Ծրագրի գործարկման և PDF-ից Markdown փոխարկման ցուցադրում](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

## Ներբեռնում և տեղադրում

1. GitHub-ի այն ճյուղում, որտեղ կա `START.bat`, ընտրեք **Code → Download ZIP**։ Ամբողջությամբ բացեք արխիվն այնպես, որ `START.bat` ֆայլը լինի անմիջապես `C:\OfflineDocs` պանակում։ Մի գործարկեք ZIP-ի ներսից։
2. Տեղադրեք [Python Windows-ի համար](https://www.python.org/downloads/windows/)՝ 64 բիթ, 3.10–3.14 տարբերակ, pip-ով և գործարկիչով։ Նշեք **Add Python to PATH**։ Դուրս եկեք վիրտուալ միջավայրից և բացեք CMD-ի նոր պատուհան։
3. Կրկնակի սեղմեք `START.bat`։ Նախ փորձարկվում է `py -3`, ապա անհրաժեշտության դեպքում՝ `python`։ Ստուգվում են գրադարանները և MarkItDown 0.1.10-ը։ Անհրաժեշտության դեպքում pip-ը համացանցից տեղադրում է փաթեթները, ապա ծրագիրը վերագործարկվում է։

> [!IMPORTANT]
> `.venv` չի ստեղծվում։ Փաթեթները ընդհանուր են ընտրված Python-ի համար և կարող են փոխել այլ ծրագրերի կախվածությունները։ Բոլոր հաշիվներին հասանելի դարձնելու համար Python-ը տեղադրեք բոլոր օգտատերերի համար։

## Փոխարկում

Ֆայլերը կամ պանակները քաշեք CMD-ի պատուհան և սեղմեք Enter։ Կամ տեղադրեք բացատներով բաժանված ուղիները՝ բացատ պարունակող ուղին վերցնելով կրկնակի չակերտների մեջ։ Ներառվում են ենթապանակները։ Դուրս գալու համար մուտքագրեք `Q` և սեղմեք Enter։

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

Տոկոսը ցույց է տալիս ֆայլերի բացման, փոխարկման և պահպանման փուլերը, ոչ թե էջերը։ Ձախողված ֆայլերը նույնպես հաշվվում են։ Արդյունքը պահպանվում է բնօրինակի կողքին՝ առանց առկա ֆայլերը փոխարինելու։

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## Ձեռքով տեղադրում և խնդիրների լուծում

CMD-ի ընտրովի հրամաններ։ Եթե `py` չկա, `py -3`-ի փոխարեն գրեք `python`։ Օգտագործեք գործարկման պահին նշված մեկնիչը։ Վերջին հրամանը փոխարկում է երկու մուտք և ավարտում աշխատանքը։

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

Եթե մուտքն արգելված է, խնդրեք ադմինիստրատորին նույն մեկնիչով կատարել միայն տեղադրման հրամանը։ Փոխարկեք սովորական իրավունքներով։ Եթե pip չկա, գործարկեք `py -3 -m ensurepip --upgrade`։ Ներբեռնման սխալի դեպքում ստուգեք կապը։

> [!NOTE]
> Օգտագործեք միայն վստահելի տեղական ֆայլեր։ Սքանավորված PDF-ի համար անհրաժեշտ է առանձին OCR։ Աղյուսակներն ու դասավորությունը կարող են փոխվել։ Ցանցի սահմանափակումը լիարժեք մեկուսացում չէ։

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
