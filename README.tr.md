# Offline Docs to Markdown · Windows CMD

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md) · [Հայերեն](README.hy.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md)

Windows CMD üzerinden yerel belgeleri ve klasörleri bulut hizmeti kullanmadan UTF-8 Markdown biçimine dönüştürün.

![Programı başlatma ve PDF dosyasını Markdown biçimine dönüştürme animasyonu](assets/console-demo.gif)

**Windows x64** · **Python 3.10–3.14** · **[MarkItDown 0.1.10](https://pypi.org/project/markitdown/0.1.10/)**

## İndirme ve kurulum

1. GitHub üzerinde `START.bat` içeren dalda **Code → Download ZIP** seçeneğine tıklayın. Arşivin tamamını `START.bat` doğrudan `C:\OfflineDocs` içinde olacak şekilde çıkarın. ZIP içinden çalıştırmayın.
2. 64 bit [Windows için Python](https://www.python.org/downloads/windows/) 3.10–3.14 sürümlerinden birini pip ve başlatıcıyla birlikte kurun. **Add Python to PATH** seçeneğini işaretleyin. Sanal ortamdan çıkıp yeni bir CMD penceresi açın.
3. `START.bat` dosyasına çift tıklayın. Önce `py -3`, gerekirse `python` denenir. Kitaplıklar ve MarkItDown 0.1.10 denetlenir. Gerektiğinde pip bağımlılıkları internetten kurar ve uygulama yeniden başlar.

> [!IMPORTANT]
> `.venv` oluşturulmaz. Paketler tüm sürümler için değil, seçilen Python kurulumu için ortaktır. Bu işlem diğer uygulamaların bağımlılıklarını değiştirebilir. Tüm hesaplardan erişim için Python’u tüm kullanıcılar için kurun.

## Dönüştürme

Dosyaları veya klasörleri CMD penceresine sürükleyip Enter tuşuna basın. Yolları aralarında boşluk bırakarak da yapıştırabilirsiniz. Boşluk içeren her yolu çift tırnak içine alın. Alt klasörler taranır. Çıkmak için `Q` yazıp Enter tuşuna basın.

```text
Drag and drop files or folders here, then press ENTER.
Or type a local path (Q to quit) > "C:\My Docs\Report.pdf" "D:\Data 2026"
```

`PDF` · `DOCX` · `PPTX` · `XLSX` · `XLS` · `CSV` · `HTML` · `HTM` · `EPUB` · `TXT` · `IPYNB` → `.md`

Yüzde, sayfa sayısını değil dosyaların açılma, dönüştürülme ve kaydedilme aşamalarını gösterir. Hatalı dosyalar da işlenmiş sayılır. Çıktı mevcut dosyaların üzerine yazılmadan kaynağın yanına kaydedilir.

```text
Report.pdf  →  Report.md  →  Report (1).md
```

## Elle kurulum ve sorun giderme

İsteğe bağlı CMD komutları aşağıdadır. `py` yoksa `py -3` yerine `python` kullanın. Başlangıçta gösterilen yorumlayıcıyı seçin. Son komut iki girdiyi dönüştürüp çıkar.

```bat
cd /d C:\OfflineDocs
py -3 -V
py -3 -s -m pip --isolated install --no-user -r requirements.txt
py -3 -s -m pip check
py -3 -s launcher.py "C:\My Docs\Report.pdf" "D:\Data 2026"
```

Erişim reddedilirse yöneticiden yalnızca kurulum komutunu aynı yorumlayıcıyla çalıştırmasını isteyin. Dönüştürmeyi normal yetkilerle yapın. pip yoksa `py -3 -m ensurepip --upgrade` çalıştırın. İndirme başarısızsa internet bağlantısını kontrol edin.

> [!NOTE]
> Yalnızca güvenilir yerel dosyaları kullanın. Taranmış PDF dosyaları ayrı OCR gerektirir. Tablolar ve düzen değişebilir. Ağ kısıtlamaları tam yalıtım sağlamaz.

---

[START.bat](START.bat) · [launcher.py](launcher.py) · [requirements.txt](requirements.txt) · [MIT](LICENSE) · [Microsoft MarkItDown](LICENSE-MarkItDown.txt) · [Third-party notices](ThirdPartyNotices.md)
