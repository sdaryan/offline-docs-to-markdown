# Belgeleri çevrimdışı olarak Markdown’a dönüştürme

[Diğer diller](README.md) · [Windows sürümünü indir](https://github.com/sdaryan/offline-docs-to-markdown/releases)

## Ne zaman kullanılır?

Güvenlik kuralları belgelerin cihazdan çıkmasına izin vermiyorsa dönüştürme işlemini 64 bit Windows bilgisayarınızda yapabilirsiniz. İnternet bağlantısı veya ayrı bir Python kurulumu gerekmez.

Metin içeren bir PDF üzerinde Claude, Gemini, Codex, Grok veya DeepSeek ile çalışacaksanız önce Markdown’a dönüştürmeyi deneyin. Metni gözden geçirin ve paylaşma izniniz varsa yalnızca soruyla ilgili bölümleri gönderin. Bu, girdi belirteçlerinin (token) sayısını ve kredi tüketimini azaltabilir; tasarruf belgeye ve hizmetin ücretlendirmesine bağlıdır. Grafikler veya sayfa düzeni önemliyse asıl belgeyi saklayın.

## Nasıl kullanılır?

1. `MarkItDown-Offline-Win64-v3.zip` arşivini indirin ve tamamını ayıklayın. `Convert.exe` ile `runtime` klasörünü aynı yerde tutun.
2. `Convert.exe` dosyasına çift tıklayın. Açılan pencerede yerel bir dosya seçip **Aç** düğmesine basın. Dilerseniz belgeyi doğrudan `Convert.exe` üzerine sürükleyip bırakın.
3. İşlem bitince metnin önizlemesi değil, kaydedilen dosyanın tam yolu gösterilir. Belgenin bulunduğu klasöre gidip örneğin `report.md` dosyasını bir metin düzenleyicide açın. Dosya varsa yeni çıktı `report (1).md` olarak kaydedilir. Klasöre yazma izniniz olmalıdır.

## Desteklenen biçimler

Metin tabanlı PDF, Word (`.docx`), PowerPoint (`.pptx`), Excel (`.xlsx`, `.xls`), CSV, yerel HTML (`.html`, `.htm`), TXT, EPUB ve Jupyter not defterleri (`.ipynb`). Sunularda her slayt ayrı bir bölümdür; metin ve tablolar alınır, resimler ve konuşmacı notları alınmaz. Taranmış PDF sayfaları için OCR desteği yoktur.

Dönüştürme motoru [Microsoft MarkItDown](https://github.com/microsoft/markitdown) projesinden gelir. Başlatıcı ve slayt biçimlendirme kodu bu projeye özgüdür. Proje açık kaynaklıdır; [MIT lisansı](LICENSE) kişisel kullanıma izin verir. Önerilerinizi [Issues bölümünde](https://github.com/sdaryan/offline-docs-to-markdown/issues) paylaşabilirsiniz. Lütfen gizli dosya eklemeyin.
