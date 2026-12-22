# TUSAŞ KAAN – 1/72 3D baskı sergi maketi

> **Uyarı:** Bu, hayran yapımı bir maket. TUSAŞ, SSB veya TSK ile hiçbir bağlantısı yok. Ölçüler ve şekil kamuya açık kaynaklardan (resmi broşür değerleri, basında çıkan P1 fotoğrafları) tahminle çıkarıldı. Teknik referans olarak kullanılmamalı.

Bu klasördeki her şey `kaan.py` scriptiyle Blender'da sıfırdan üretilir (bmesh + Exact boolean). Elle düzenlenmiş dosya yoktur.

```
blender --background --factory-startup --python kaan.py -- C:\Users\maket\Desktop\kaan
```

Script her çalıştığında `renksiz_STL/`, `renkli_OBJ/` ve `renkli_GLB/` klasörlerini temizleyip yeniden yazar, `kaan.blend` dosyasını kaydeder ve `.blend1` yedeğini siler. Blender'da dosya açıksa **Dosya → Geri Döndür** ile yenilenir.

## Ölçüler ve kaynaklar

| | Gerçek uçak | Maket (1/72) |
|---|---|---|
| Boy | 20,3 m | 281,9 mm |
| Kanat açıklığı | 13,4 m | 186,1 mm |
| Yükseklik (teker yok) | 5 m (takım dahil) | 57,2 mm |

- Ölçüler TUSAŞ broşüründen alındı (20,3 × 13,4 × 5 m, kanat alanı 71,6 m²).
- Model P1 (en yeni prototip) yapılandırmasına göre kuruldu. Şekil, P0 ve P1 fotoğraflarından ve Vakıf Mağaza'nın 1/48 maketinden oranlanarak çıkarıldı; sayıların çoğu tahmindir.
  - gövde: kesit ve çevre çözünürlüğü yüksek, chine hattı keskin; renkli dosyalarda yüzler yumuşak gölgelenir, chine ve kapak kenarları keskin kalır
  - tek parça kanopi: ön cam alt çerçevesi, ön cam tepesi, arka çerçeve ve kokpit arkası ayrım çizgisi oyuk olarak işli. Kanopi önünde fasetli Karat IRST, burun altında fasetli Toygun EO kapağı
  - hava alıkları P1'deki gibi kanopi hizasında (x ≈ 6,3 m), eğik kesimli ağız, iç tarafta DSI benzeri gövde şişkinliği. İç cep 13 mm derin (kontrol: en az 3 mm)
  - ikiz F110 lülesi: dış yüzde 16 petal çizgisi (uzun ve kısa dönüşümlü) ve iki halka çizgisi, içte kademeli delik, flameholder halkası, türbin hub'ı ve 3 destek
  - kanat ve yatay kuyruk uçları kesik (stealth), dikey kuyruk ucu eğik kesik. Dikey kuyruklar 22° dışa yatık
  - flaperon, aileron, hücum kenarı flap, rudder ve stabilize pivot çizgileri 0,5 mm derinde, panel çizgileri 0,6 × 0,4 mm
  - silah bölmesi kapakları, ön ve ana iniş takımı kapakları (kapalı), testere dişli kapak kenarları, iki pitot, dorsal ve karın bıçak antenleri
- Renk P0 prototipindeki gibi orta-açık gri.
- İşaretler:
  - dikey kuyrukların üst-ön köşesinde Türk bayrağı (resmi oranlarla)
  - kanat üstünde kırmızı daire içinde ay-yıldız
  - orta gövde yanlarında KAAN yazısı

## Klasörler

| Klasör | İçerik |
|---|---|
| `renksiz_STL/` | Baskıya hazır 11 parça. Baskı yönünde ve düz yüzü tablada. Hepsi manifold (açık kenar 0) ve her biri 20 cm'nin altında. |
| `renkli_OBJ/`, `renkli_GLB/` | Aynı parçaların renkli hali, mm ölçeğinde (1 birim = 1 mm). `00_kaan_tamami` dosyası takılmış uçağı standıyla birlikte, sergi duruşunda içerir. |
| `kaan.blend` | Renkli sahne, uçak standda. Görünüm ayarı mm'ye göre: kesme mesafesi 0,5–20000, düz bakış. |
| `render_*.png` | Kontrol görüntüleri: stand (3/4, yan, önden, arka) ve uçağın üst, alt, ön, yan görünüşleri. |

Uçaktaki işaretler (bayrak, rozet, KAAN yazısı) yalnızca renkli dosyalarda ve render'larda var, STL'de yok. Kaidedeki ay-yıldız ve KAAN yazısı ise 0,6 mm kabartma olarak STL'nin içinde. Tek renk baskıdan sonra boyayla ya da çıkartmayla uygulanır.

## Parçalar

| No | Parça | Ölçü (mm) | Nasıl basılır |
|---|---|---|---|
| 01 | Gövde üst-ön (burun + kanopi) | 106 × 57 × 21 | Kesik yüz tablada |
| 02 | Gövde üst-arka | 176 × 60 × 18 | Kesik yüz tablada |
| 03 | Gövde alt-ön | 131 × 58 × 13 | Kesik yüz tablada (karın yukarıda) |
| 04 | Gövde alt-arka (stand yuvası burada) | 150 × 59 × 13 | Kesik yüz tablada |
| 05 / 06 | Kanat sağ / sol | 96 × 73 × 4,4 | Alt yüz tablada |
| 07 / 08 | Dikey kuyruk sağ / sol | 56 × 47 × 3,3 | Dış yüz tablada |
| 09 / 10 | Yatay kuyruk sağ / sol | 54 × 44 × 2,6 | Alt yüz tablada |
| 11 | Stand (kaide + eğik direk + altıgen pim) | 170 × 91 × 69 | Kaide tablada, direk 20° eğik (destek gerekmez) |

Gövde dört parçaya bölündü. Ayırma düzlemi kanadın alt yüzüyle aynı hizada. Üst ve alt yarının enine ek yerleri birbirinden kaydırıldı (üstte kanopinin arkası, altta 2 cm geride), böylece ekler aynı hizaya gelmez ve gövde daha sağlam olur.

## Baskı ayarları (0,4 mm uç, tek renk filament)

- Katman 0,12–0,16 mm. Kanat ve kuyruk kenarları 0,6 mm kalınlıkta olduğu için ince katman daha iyi sonuç verir.
- Duvar 3 çizgi, dolgu %15–20. Stand için %25 yeterli.
- **Destek gerekmez.** Bütün parçalar düz yüzüyle tablada.
- Panel çizgileri 0,6 mm genişlik ve 0,4 mm derinlikte, 0,4 mm uçla çıkar. Daha ince detay bilerek konmadı.
- İlk katman iyi yapışsın, çünkü kanat ve kuyruklar ince ve geniş.

## Yapıştırma sırası

1. **Pimleri hazırla:** 1,75 mm filamentten **14 adet × 8 mm** parça kes. Bunlar gövde parçalarını hizalayan pimler. Delikler 1,9 mm çapında ve her parçada 4 mm derinlikte.
2. **Yatay kuyruklar (09/10):** Tırnak, kuyruk kirişinin altında, üst-arka gövdedeki (02) oluğa girer. Kuyruğu alt-arka gövdenin (04) kirişi üstüne yerleştir. Kanatta olduğu gibi tırnak iki yarı arasında sıkışır.
3. **Kanatlar (05/06):** Kök tırnağı (2,0 mm kalınlık, altı parmaklı) gövde yanındaki yuvaya oturur. Yuva üst-arka gövdenin (02) alt yüzünde açık bir oluktur. Oluktaki ince kaburgalar parmakların arasına girer, tavan da bunlar sayesinde desteksiz basılır. Kanadı alt-arka gövdenin üstüne yerleştir, sonra üst yarıyı kapat. Tırnak iki yarının arasında sıkışır.
4. **Gövdenin alt yarısı:** 03 ve 04'ü uç uca, 2 pimle birleştir (enine ek).
5. **Gövdenin üst yarısı:** 01 ve 02'yi uç uca, 2 pimle birleştir.
6. **Üst ve alt yarı:** Ortadaki 10 pim deliğine pimleri tak, iki yarıyı kapatıp yapıştır. Kanat ve yatay kuyruk tırnakları bu adımda arada kilitlenir.
7. **Dikey kuyruklar (07/08):** Tırnağı üst-arka gövdedeki eğik yuvaya bastır. Yuva kuyruğu 22° yatıklığında tutar.
8. **Stand:** Altıgen pimi karındaki altıgen yuvaya tak. Yuva dönmeyi ve kaymayı engeller. Direk, yuva ve pim aynı eğik eksende. Uçak burnu 15° yukarıda ve yaklaşık 20° yatışta durur (sol kanat seyirciye doğru alçakta). Yapıştırmak gerekmez, istersen bir damla yapıştırıcı yeter.

## Stand

- Kaide 170 × 90 × 12 mm, düz dikdörtgen, dik kenarlı, pahsız. Uzun ön yüzünde 0,6 mm kabartma ay-yıldız ve "KAAN" yazısı (Arial Black, harf boyu 8 mm). Ay-yıldız bayrak oranlarında, yıldız hilalin açık tarafında; sağ alt köşede 2 mm küçük "OTS" (0,4 mm kabartma) var.
- Direk 9 mm çapında, tabandan seyirciye (öne) doğru 20° eğik. Altıgen pim 6,0 mm, yuva 6,3 mm (0,15 mm boşluk). Tek parça basılır, direğin eğimi 45°'nin çok altında olduğu için destek gerekmez.
- Kaide dolu basılırsa 187 cm³ eder. Dolguyu %10-15 tutmak yeter, ağırlık zaten stand'ın devrilmemesine yarıyor.
- Aynı eksen kontrolü her çalıştırmada yapılır: pim köşeleri yuva altıgeninin içinde kalıyor mu ve yan boşluk 0,05-0,4 mm arasında mı.

Bütün geçmelerde 0,2 mm boşluk var (kanat ve yatay kuyruk tırnaklarında pay yalnız üstte, 0,4 mm). Sıkı gelirse yuvayı hafifçe zımparala.

## Her çalıştırmada yapılan kontroller

Script sonunda `SONUC: TUM KONTROLLER GECTI` yazar. Hata varsa sebebini listeler.

- **Manifold:** Her parçada açık kenar sayısı 0.
- **Boyut:** Her parça 20 cm'nin altında ve tablaya oturan düz bir yüzü var.
- **Çakışma:** Takılmış durumda parçalar birbirine girmiyor. Bu, stand ve uçak dahil bütün parça çiftleri için kontrol edilir. Yüz yüze temas eden parçalarda Exact boolean yanılabildiği için, şüpheli çıkan sonuç 0,05 mm içe büzülmüş kopyalarla yeniden ölçülür. Eşik 5 mm³.
- **Denge:** Uçak ile stand birlikteyken ağırlık merkezi kaide izdüşümünün içinde. Son çalıştırmada merkezden 0,3 mm sapma çıktı, kaide kenarına en yakın uzaklık 44,9 mm. En az 10 mm pay aranır.
- **Hava alığı cebi:** Ağızdan arka duvara en az 3 mm derinlik aranır (şu an 13,2 mm).
- **Stand açıları:** Burun 15°, kanat eğimi 19°, direk 20° yazdırılır.

## Lisans

- Kod (`kaan.py`): MIT, bkz. `LICENSE`
- Modeller, renderlar ve diğer dosyalar: CC BY 4.0, bkz. `LICENSE-MODELS`
- "KAAN" adı ve gerçek uçağın tasarımı ilgili hak sahiplerine aittir.
