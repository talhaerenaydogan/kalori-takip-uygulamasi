# kalori-takip-uygulamasi
# Boy ve Kilo Endeksli Günlük Kalori Takip Uygulaması

Programlamaya Giriş dersi kapsamında Python kullanılarak geliştirilmiş; kullanıcının boy ve kilo bilgilerine göre Vücut Kitle İndeksini (VKİ) hesaplayan, ideal kilo ve günlük kalori hedefi öneren konsol tabanlı kişisel takip uygulamasıdır.

## Projenin Amacı
Özellikle kilo alma sürecindeki bireylerin karmaşık uygulamalarla vakit kaybetmeden; boy ve kilolarına göre almaları gereken minimum günlük kalori miktarını görmelerini, gün içinde tükettikleri ana ve ara öğünleri kaydederek kalori hedeflerine ulaşıp ulaşmadıklarını kolayca takip etmelerini sağlamaktır.

## Özellikler
* **VKİ ve İdeal Kilo Analizi:** Girilen boy (cm) ve kilo (kg) değerlerine göre Vücut Kitle İndeksini (kg/m²) hesaplar ve ideal kilo (VKİ 22 baz alınarak) için alınması gereken kilo farkını gösterir.
* **Otomatik Kalori Hedefi Önerisi:** Kullanıcının mevcut durumuna göre günlük minimum kalori hedefi önerir veya kullanıcının kendi belirlediği hedefi kullanmasına izin verir.
* **Öğün Bazlı Kayıt:** Tüketilen yemekleri `Ana Öğün` veya `Ara Öğün` etiketi ve kalori miktarıyla birlikte liste içinde sözlük (`dict`) yapısında saklar.
* **Anlık Gün Sonu Raporu:** Yenilen tüm öğünleri numaralandırarak listeler, alınan toplam kaloriyi hedefle karşılaştırır ve kalan veya aşılan (kalori fazlası) miktarı bildirir.
* **Hata Yakalama (`try-except`):** Sayısal değer girilmesi gereken alanlara metin veya negatif değer girildiğinde programın çökmesini önleyerek kullanıcıyı uyarır.

## Yapay Zeka Araçlarının Kullanımı
Kişisel kullanım için Gemini yardımı ile uzun süredir var olan fikir uygulamaya dökülmüştür. İstenilen sadelikte bir çalışma yapılmasına odaklanılmıştır. Kodların yazılması Gemini'ye aittir. Yazılan satırların tamamının Claude AI yardımı ile sağlaması yapılmıştır.

## Kurulum ve Çalıştırma
Bu projeyi çalıştırmak için bilgisayarınızda **Python 3** yüklü olmalıdır.

1. Bu depodaki `.py` dosyasını bilgisayarınıza indirin (veya sağ üstteki **Code -> Download ZIP** seçeneği ile projeyi indirin).
2. Bilgisayarınızda **Terminal** (Windows için CMD veya PowerShell) penceresini açın.
3. `cd` komutu ile dosyanın bulunduğu klasöre gidin (örneğin dosya Masaüstünde ise):
   ```bash
   cd Desktop
