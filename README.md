# TUSAŞ KAAN – 1/72 3D baskı sergi maketi

> **Uyarı:** Bu, hayran yapımı bir maket. TUSAŞ, SSB veya TSK ile hiçbir bağlantısı yok. Ölçüler ve şekil kamuya açık kaynaklardan (resmi broşür değerleri, basında çıkan P0 ve P1 fotoğrafları) tahminle çıkarıldı. Teknik referans olarak kullanılmamalı.

Bu klasördeki her şey `kaan.py` scriptiyle Blender'da sıfırdan üretilir (bmesh + Exact boolean). Elle düzenlenmiş dosya yoktur.

```
blender --background --factory-startup --python kaan.py -- C:\Users\maket\Desktop\kaan
```

Script her çalıştığında `renksiz_STL/`, `renkli_OBJ/` ve `renkli_GLB/` klasörlerini temizleyip yeniden yazar, `kaan.blend` dosyasını kaydeder ve `.blend1` yedeğini siler. Blender'da dosya açıksa **Dosya → Geri Döndür** ile yenilenir.

## Ölçüler ve kaynaklar

| | Gerçek uçak | Maket (1/72) |
|---|---|---|
| Boy | 20,3 m | gövde ve lüle 281,9 mm, kuyruk uçlarıyla 295,8 mm |
| Kanat açıklığı | 13,4 m | 186,1 mm |
| Yükseklik (teker yok) | 5 m (takım dahil) | 50,7 mm |

- Ölçüler TUSAŞ broşüründen alındı (20,3 × 13,4 × 5 m, kanat alanı 71,6 m²).
- Gövde biçimi P1'e göre kuruldu, boya P0'ın boyası. Şekil fotoğraflardan oranlanarak çıkarıldı; sayıların çoğu tahmindir.

| Ayrıntı | Nereden |
|---|---|
| Kanopi: kısa cam, kalın ön cam kemeri ve arka çerçeve, köşeli alt kenar, arkasında aynı kesitle alçalan sırt | P0 ve P1 |
| Üstten köşeli hava alığı omuzları | P0 ve P1 (hangarda üstten kare) |
| İki kenarı da geriye yatık dikey kuyruk (hücum 37°, firar 16°, uç veteri kökün %58'i, 26° dışa yatık) | P0 ve P1 yan kareleri |
| Burun altındaki Toygun EO kapağı, kanopi önündeki Karat IRST, büyük alıklar | P1 |
| Boya: açık mavi-gri gövde ve kanat, orta gri ön gövde, üstünde geriye uzanan açık ince çizgiler, kanopi arkasında kirli beyaz zemin, kanat kökünde küçük krem dikdörtgenler, koyu alık yanı, burun altı yanı ve dikey kuyruklar, krem yatay kuyruklar ve firar kenarı yüzeyleri, yeşil kuyruk kökü; yerleşim ve renkler fotoğraftan göz kararıyla | P0 |
| Kanopi arkasında üst yanda KAAN yazısı (A'lar yatay çizgisiz düz harfler), dikey kuyrukta bayrak ve altında yeşil-beyaz işaret | P0 |

- Kanat üstünde milliyet işareti yok; bakılan üstten karelerde de yok. Kuyruktaki şirket logosu konmadı.
- Ayrıca: ikiz F110 lülesi (petal ve halka çizgileri, kademeli delik, flameholder, türbin hub'ı), kesik kanat ve kuyruk uçları, 0,5 mm kumanda yüzeyi çizgileri, 0,6 × 0,4 mm panel çizgileri, kapalı silah bölmesi ve iniş takımı kapakları, iki pitot, bıçak antenler. Hava alığı cebi 13 mm derin (kontrol: en az 3 mm).

## Klasörler

| Klasör | İçerik |
|---|---|
| `renksiz_STL/` | Baskıya hazır 11 parça. Baskı yönünde ve düz yüzü tablada. Hepsi manifold (açık kenar 0) ve her biri 20 cm'nin altında. |
| `renkli_OBJ/`, `renkli_GLB/` | Aynı parçaların renkli hali, mm ölçeğinde (1 birim = 1 mm). `00_kaan_tamami` dosyası takılmış uçağı standıyla birlikte, sergi duruşunda içerir. |
| `kaan.blend` | Renkli sahne, uçak standda. Görünüm ayarı mm'ye göre: kesme mesafesi 0,5–20000, düz bakış. |
| `render_*.png` | Kontrol görüntüleri: stand (3/4, yan, önden, arka), uçağın üst, alt, ön, yan görünüşleri, burun yakın planı ve parçalar. |

Uçaktaki boya ve işaretler (bayrak, KAAN yazısı) yalnızca renkli dosyalarda ve render'larda var, STL'de yok. Kaidedeki ay-yıldız ve KAAN yazısı ise 0,6 mm kabartma olarak STL'nin içinde. Tek renk baskıdan sonra boyayla ya da çıkartmayla uygulanır.

## Parçalar

| No | Parça | Ölçü (mm) | Nasıl basılır |
|---|---|---|---|
| 01 | Gövde üst-ön (burun + kanopi) | 120,8 × 59,4 × 21 | Kesik yüz tablada |
| 02 | Gövde üst-arka | 175 × 61 × 17 | Kesik yüz tablada |
| 03 | Gövde alt-ön | 137,6 × 59 × 13 | Kesik yüz tablada (karın yukarıda) |
| 04 | Gövde alt-arka (stand yuvası burada) | 157 × 59 × 13 | Kesik yüz tablada |
| 05 / 06 | Kanat sağ / sol | 89 × 73 × 4,4 | Alt yüz tablada |
| 07 / 08 | Dikey kuyruk sağ / sol | 50 × 40 × 3,3 | Dış yüz tablada |
| 09 / 10 | Yatay kuyruk sağ / sol | 64 × 47 × 2,6 | Alt yüz tablada |
| 11 | Stand (kaide + eğik direk + altıgen pim) | 170 × 91 × 73 | Kaide tablada, direk 20° eğik (destek gerekmez) |

Ölçüler her parçayı içine alan en küçük dikdörtgen tabanına göre. Hepsi A1 mini (180 × 180) ve Ender-3 V3 SE tablasına sığar.

Gövde dört parçaya bölündü. Ayırma düzlemi kanadın alt yüzüyle aynı hizada. Üst ve alt yarının enine ek yerleri birbirinden kaydırıldı (üstte burundan 121 mm, altta 139 mm), böylece ekler aynı hizaya gelmez ve gövde daha sağlam olur.

## Baskı ayarları (0,4 mm uç, tek renk filament)

- Katman 0,12–0,16 mm. Kanat ve kuyruk kenarları 0,6 mm kalınlıkta olduğu için ince katman daha iyi sonuç verir.
- Duvar 3 çizgi, dolgu %15–20. Stand için %25 yeterli.
- **Destek gerekmez.** Bütün parçalar düz yüzüyle tablada.
- Panel çizgileri 0,6 mm genişlik ve 0,4 mm derinlikte, 0,4 mm uçla çıkar. Daha ince detay bilerek konmadı.
- İlk katman iyi yapışsın, çünkü kanat ve kuyruklar ince ve geniş.

Henüz basılıp denenmedi; geçmeler yalnızca dosya üzerinde kontrol edildi.

## Yapıştırma sırası

Kanat ve kuyrukların her biri yalnız kendi yuvasına, doğru yüzü üstte girer; yuvalardaki kaburga yerleri farklıdır. Tırnak girmiyorsa parça yanlış yerdedir, zorlama.

1. **Pimleri hazırla:** 1,75 mm filamentten **14 adet × 7,5 mm** parça kes. Bunlar gövde parçalarını hizalayan pimler. Delikler 2,1 mm çapında ve her parçada 4 mm derinlikte; pim biraz kısa olduğu için yarılar tam kapanır.
2. **Yatay kuyruklar (09/10):** Tırnak, kuyruk kirişinin altında, üst-arka gövdedeki (02) oluğa girer. Kuyruğu alt-arka gövdenin (04) kirişi üstüne yerleştir. Kanatta olduğu gibi tırnak iki yarı arasında sıkışır.
3. **Kanatlar (05/06):** Kök tırnağı (2,0 mm kalınlık, altı parmaklı) gövde yanındaki yuvaya oturur. Yuva üst-arka gövdenin (02) alt yüzünde açık bir oluktur. Oluktaki ince kaburgalar parmakların arasına girer, tavan da bunlar sayesinde desteksiz basılır. Kanadı alt-arka gövdenin üstüne yerleştir, sonra üst yarıyı kapat. Tırnak iki yarının arasında sıkışır.
4. **Gövdenin alt yarısı:** 03 ve 04'ü uç uca, 2 pimle birleştir (enine ek).
5. **Gövdenin üst yarısı:** 01 ve 02'yi uç uca, 2 pimle birleştir.
6. **Üst ve alt yarı:** Ortadaki 10 pim deliğine pimleri tak, iki yarıyı kapatıp yapıştır. Kanat ve yatay kuyruk tırnakları bu adımda arada kilitlenir.
7. **Dikey kuyruklar (07/08):** Tırnağı üst-arka gövdedeki eğik yuvaya bastır. Yuva kuyruğu 26° yatıklığında tutar.
8. **Stand:** Altıgen pimi karındaki altıgen yuvaya tak. Yuva dönmeyi ve kaymayı engeller. Direk, yuva ve pim aynı eğik eksende. Uçak burnu 15° yukarıda ve yaklaşık 20° yatışta durur (sol kanat seyirciye doğru alçakta). Yapıştırmak gerekmez, istersen bir damla yapıştırıcı yeter.

## Stand

- Kaide 170 × 90 × 12 mm, düz dikdörtgen, dik kenarlı, pahsız. Uzun ön yüzünde 0,6 mm kabartma ay-yıldız ve "KAAN" yazısı (Arial Black, harf boyu 8 mm). Ay-yıldız bayrak oranlarında, yıldız hilalin açık tarafında; sağ alt köşede 2 mm küçük "OTS" (0,4 mm kabartma) var.
- Direk 9 mm çapında, tabandan seyirciye (öne) doğru 20° eğik. Altıgen pim 6,0 mm, yuva 6,3 mm (0,15 mm boşluk). Tek parça basılır, direğin eğimi 45°'nin çok altında olduğu için destek gerekmez.
- Kaide dolu basılırsa 187 cm³ eder. Dolguyu %10-15 tutmak yeter, ağırlık zaten stand'ın devrilmemesine yarıyor.
- Aynı eksen kontrolü her çalıştırmada yapılır: pim köşeleri yuva altıgeninin içinde kalıyor mu ve yan boşluk 0,05-0,4 mm arasında mı.

Tırnak yuvalarında her yanda 0,2 mm boşluk var (tırnak ucunda kanat ve yatay kuyrukta 0,3). Kanat ve yatay kuyrukta kalınlık payı yalnız üstte, 0,4 mm: tırnak yuvanın tabanına oturur. Stand pimi yuvada 0,15 mm boşluklu. Sıkı gelirse yuvayı hafifçe zımparala.

## Emin olunmayanlar

- Dikey kuyruk açıları ve veterleri, kanopinin boyu ve genişliği, alık omuzlarının yeri eğik açıdan çekilmiş fotoğraflardan hesaplandı; birkaç derece ve 0,3-0,5 m (maketde 4-7 mm) sapabilir.
- Resmi boy 20,3 m. Makette yatay kuyruk ve kiriş uçları lülenin arkasına taştığı için uçtan uca 21,3 m eder.
- Boyadaki dikdörtgenlerin tek tek yeri fotoğraftakiyle aynı değil, yalnız düzen benzer.
- Alt yüz boyası ve panel yerleri tahmin.

## Fotoğraf kaynakları

Dosyalar indirilmedi, yalnız bakılarak ölçü alındı.

- armyrecognition.com: P1 taksi testi haberindeki P1/P0 yan karşılaştırma görseli
- Basında yayımlanan, üç prototipin hangarda üstten karesi
- P0 ilk uçuş kalkış karesi (alttan 3/4)
- P0 ve P1'in hangarda yan yana karesi (X, Tr tech)

## Her çalıştırmada yapılan kontroller

Script sonunda `SONUC: TUM KONTROLLER GECTI` yazar. Hata varsa sebebini listeler.

- **Manifold:** Her parçada açık kenar sayısı 0.
- **Boyut:** Her parça 20 cm'nin altında ve tablaya oturan düz bir yüzü var.
- **Çakışma:** Takılmış durumda parçalar birbirine girmiyor. Bu, stand ve uçak dahil bütün parça çiftleri için kontrol edilir. Yüz yüze temas eden parçalarda Exact boolean yanılabildiği için, şüpheli çıkan sonuç 0,05 mm içe büzülmüş kopyalarla yeniden ölçülür. Eşik 5 mm³.
- **Denge:** Uçak ile stand birlikteyken ağırlık merkezi kaide izdüşümünün içinde. Son çalıştırmada merkezden 0,2 mm sapma çıktı, kaide kenarına en yakın uzaklık 44,9 mm. En az 10 mm pay aranır.
- **Hava alığı cebi:** Ağızdan arka duvara en az 3 mm derinlik aranır (şu an 13,2 mm).
- **Stand açıları:** Burun 15°, kanat eğimi 19°, direk 20° yazdırılır.

## Lisans

- Kod (`kaan.py`): MIT, bkz. `LICENSE`
- Modeller, renderlar ve diğer dosyalar: CC BY 4.0, bkz. `LICENSE-MODELS`
- "KAAN" adı ve gerçek uçağın tasarımı ilgili hak sahiplerine aittir.
