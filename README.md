[English](#english) · [Türkçe](#turkce)

![KAAN maketi standında](render_stand_34.png)

<a id="english"></a>

# TUSAŞ KAAN – 1/72 3D-printable display model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is a fan-made model. It has no connection with TUSAŞ, SSB or TSK. Dimensions and shape were estimated from public sources (official brochure values, press photos of the second prototype (P1)). Do not use it as a technical reference.

Everything in this folder is generated from scratch in Blender by the `kaan.py` script (bmesh + Exact boolean). There are no hand-edited files.

```
blender --background --factory-startup --python kaan.py -- C:\Users\maket\Desktop\kaan
```

Each run of the script clears and rewrites the `renksiz_STL/`, `renkli_OBJ/` and `renkli_GLB/` folders, saves `kaan.blend` and deletes the `.blend1` backup. If the file is open in Blender, reload it with **File → Revert**.

## Dimensions and sources

| | Real aircraft | Model (1/72) |
|---|---|---|
| Length | 20.3 m (brochure) | fuselage and tail 299 mm, 321.6 mm with nose probe |
| Wingspan | 13.4 m | 186.1 mm |
| Height (without wheels) | 5 m (with gear) | 50.7 mm |

- Dimensions are from the TUSAŞ brochure (20.3 × 13.4 × 5 m, wing area 71.6 m²).
- Shape and paint follow the second prototype (P1, first flight 24 December 2026). Measurements were taken by fitting a camera to four frames of P1 (median error 2-5 px, scale 13.4 m span); the numbers are still estimates.

| From nose (m) | Model | Note |
|---|---|---|
| Vertical tail root / tip leading / tip trailing | 14.9 / 16.7 / 18.5 | |
| Nozzle exit (x, sideways from centre) | 19.3 / 0.98 | photo 19.1 / 1.15; the middle cone between them ends at 20.8 m |
| Horizontal tail trailing inner corner / outer tip | x 21.6 (y 2.85) / y 5.05 | trailing edge offset forward toward the outside, flat tip |
| Wing tip | y 6.7, cut straight | |
| Nose probe tip | -1.57 | |

| Detail | From |
|---|---|
| Canopy: one-piece dark glass, thin dark arch at the front third, straight lower edge, yellow frame swept back at the rear | P1 |
| Angular air intake shoulders seen from above | P1 |
| Vertical tail with both edges swept back (37° leading, 16° trailing, canted 26° outward) | P1 side and front frames |
| Small flat greenish bulge under the nose (0.6 mm), two short projections on each side behind the radome, large intakes. No IRST and EO cover as on P0 | P1 |
| Paint: off-white fuselage, grey-beige wing centre box, sawtooth dark grey radome, yellow-green canopy frame, intake lip, wing root patch, narrow toothed ring around the nozzles, one rectangular and two square hatches on the back, dark tail tips, yellow and dark grey strip at the rudder hinge, dark hexagonal and quadrilateral panels on the forward fuselage, dark metallic nozzles | P1 |
| Flag and number TUS-A001 on the vertical tail, readable from its own side on both sides | P1 |

- No national marking on top of the wing; none in the top views examined either. The company logo on the tail was not added. KAAN lettering was not added to the fuselage because P1 has none.
- Also: twin F110 nozzles (petal and ring lines, stepped bore, flameholder, turbine hub), flat wing and tail tips, separately fitted nose probe, 0.5 mm control surface lines, 0.6 × 0.4 mm panel lines, closed weapon bay and landing gear doors, two short projections on the nose sides, blade antennas on the underside. The air intake pocket is 13 mm deep (check: at least 3 mm).

## Folders

| Folder | Contents |
|---|---|
| `renksiz_STL/` | 12 print-ready parts. In print orientation with the flat face on the bed. All manifold (0 open edges) and each under 20 cm. |
| `renkli_OBJ/`, `renkli_GLB/` | Colour versions of the same parts, in mm (1 unit = 1 mm). The `00_kaan_tamami` file holds the assembled aircraft with its stand, in display pose. |
| `kaan.blend` | Colour scene, aircraft on the stand. View set for mm: clipping 0.5–20000, straight view. |
| `render_*.png` | Check images: stand (3/4, side, front, rear), top, bottom, front and side views of the aircraft, nose close-up and parts. |

The paint and markings on the aircraft (flag, tail number) are only in the colour files and renders, not in the STL. The crescent and star and KAAN lettering on the base are in the STL as 0.6 mm raised detail. After a single-colour print, apply them with paint or decals.

## Parts

| No | Part | Size (mm) | How to print |
|---|---|---|---|
| 01 | Fuselage upper front (nose + canopy) | 115.3 × 59.4 × 21 | Cut face on the bed |
| 02 | Fuselage upper rear | 168 × 61 × 17 | Cut face on the bed |
| 03 | Fuselage lower front | 137.6 × 59 × 13 | Cut face on the bed (belly up) |
| 04 | Fuselage lower rear (stand socket is here) | 150 × 59 × 13 | Cut face on the bed |
| 05 / 06 | Wing right / left | 89 × 73 × 4.4 | Underside on the bed |
| 07 / 08 | Vertical tail right / left | 49 × 40 × 3.3 | Outer face on the bed |
| 09 / 10 | Horizontal tail right / left | 69 × 48 × 2.6 | Underside on the bed |
| 11 | Stand (base + tilted post + hex pin) | 170 × 91 × 75 | Base on the bed, post tilted 20° (no support needed) |
| 12 | Nose probe (top of the nose tip, rod and flat pin in one piece) | 35 × 5.5 × 2.2 | Cut face on the bed |

Sizes are by the smallest rectangular box enclosing each part. All fit the A1 mini (180 × 180) and Ender-3 V3 SE beds.

The fuselage is split into four parts. The split plane is level with the underside of the wing. The cross joints of the upper and lower halves are staggered (121 mm from the nose on top, 139 mm below), so the joints do not line up and the fuselage is stronger.

## Print settings (0.4 mm nozzle, single-colour filament)

- Layer 0.12–0.16 mm. Wing and tail edges are 0.6 mm thick, so thinner layers give better results.
- Walls 3 lines, infill 15–20%. 25% is enough for the stand.
- **Supports are on only for `02_govde_ust_arka`** ([BASKI.md](BASKI.md)); the other parts need none. All parts have their flat face on the bed.
- Panel lines are 0.6 mm wide and 0.4 mm deep and come out with a 0.4 mm nozzle. Finer detail was deliberately left out.
- Get good first-layer adhesion, because the wings and tails are thin and wide.

It has not been printed or tried yet; the joints were checked on the files only.

## Gluing order

Each wing and tail goes only into its own slot, right side up; the rib positions in the slots differ. If the tab does not go in, the part is in the wrong place, do not force it.

1. **Prepare the pins:** cut **14 pieces × 7.5 mm** from 1.75 mm filament. These pins align the fuselage parts. The holes are 2.1 mm in diameter and 4 mm deep in each part; the pin is a little short, so the halves close fully.
2. **Horizontal tails (09/10):** the tab goes into the groove in the upper rear fuselage (02), under the tail boom. Place the tail on top of the boom of the lower rear fuselage (04). As with the wing, the tab is clamped between the two halves.
3. **Wings (05/06):** the root tab (2.0 mm thick, six fingers) seats in the slot on the fuselage side. The slot is an open groove in the underside of the upper rear fuselage (02). Thin ribs in the groove go between the fingers, and thanks to them the ceiling prints without supports. Place the wing on the lower rear fuselage, then close the upper half. The tab is clamped between the two halves.
4. **Lower half of the fuselage:** join 03 and 04 end to end with 2 pins (cross joint).
5. **Upper half of the fuselage:** join 01 and 02 end to end with 2 pins. Lay the flat pin of the nose probe (12) into the groove under 01; it is clamped when the lower half closes. If it breaks, the aircraft is still complete without the probe, only a 5 mm upper half is missing at the very tip of the nose.
6. **Upper and lower halves:** put the pins into the 10 pin holes in the middle, close the two halves and glue. The wing and horizontal tail tabs are locked in between at this step.
7. **Vertical tails (07/08):** press the tab into the tilted slot in the upper rear fuselage. The slot holds the tail at its 26° cant.
8. **Stand:** fit the hex pin into the hex socket in the belly. The socket stops rotation and sliding. Post, socket and pin are on the same tilted axis. The aircraft sits with its nose 15° up and banked about 20° (left wing low toward the viewer). Gluing is not needed; add a drop of glue if you like.

## Stand

- Base 170 × 90 × 12 mm, a flat rectangle with vertical edges, no chamfer. On its long front face, a 0.6 mm raised crescent and star and "KAAN" lettering (Arial Black, letter height 8 mm). The crescent and star are in flag proportions, with the star on the open side of the crescent; a small 2 mm "OTS" (0.4 mm raised) is in the bottom right corner.
- The post is 9 mm in diameter, tilted 20° from the base toward the viewer (forward). Hex pin 6.0 mm, socket 6.3 mm (0.15 mm clearance). Printed in one piece; no support needed because the post's lean is far below 45°.
- Printed solid, the base is 187 cm³. Keeping infill at 10-15% is enough; the weight only helps keep the stand from tipping.
- The same axis check is done on every run: do the pin corners stay inside the socket hexagon and is the side clearance between 0.05 and 0.4 mm.

Tab slots have 0.2 mm clearance on each side (0.3 at the tab end on the wing and horizontal tail). On the wing and horizontal tail the thickness allowance is on top only, 0.4 mm: the tab sits on the floor of the slot. The stand pin has 0.15 mm clearance in its socket. If tight, sand the slot lightly.

## Uncertainties

- Vertical tail angles and chords, canopy length and width, and the position of the intake shoulders were calculated from angled photos; they may be off by a few degrees and 0.3-0.5 m (4-7 mm on the model).
- The official length is 20.3 m. On the model, because the horizontal tail and boom tips overhang at the back, nose to tail tip comes to 21.6 m.
- The positions of the yellow-green areas and dark windows are by eye.
- The differences measured at the wing leading root, canopy rear frame and intake mouth are 0.3-0.5 m; they were not changed because they are under 2% or from a single frame.
- Underside paint and panel positions are guesses.

## Photo sources

The files were not downloaded; measurements were taken by viewing only.

- NTV/AA, 24 December 2026 first flight and taxi frames (left side, front, rear, top rear): https://www.ntv.com.tr/turkiye/galeri-kaanin-yeni-ucusundan-yeni-goruntuler-1757252
- The Aviationist, second prototype taxi test (top right 3/4): https://theaviationist.com/2026/08/01/second-prototype-kaan-taxi-trials/
- Quwa, P1 flight frame (right rear)

## Checks run every time

At the end the script writes `SONUC: TUM KONTROLLER GECTI` (all checks passed). If there is an error it lists the reason.

- **Manifold:** every part has 0 open edges.
- **Size:** every part is under 20 cm and has a flat face that sits on the bed.
- **Collision:** assembled, the parts do not intersect. This is checked for all part pairs, including stand and aircraft. Because Exact boolean can err on parts touching face to face, a suspicious result is measured again with copies shrunk inward by 0.05 mm. Threshold 5 mm³.
- **Balance:** with aircraft and stand together, the centre of gravity is inside the footprint of the base. In the last run the offset from the centre was 0.2 mm, the shortest distance to the base edge 44.9 mm. A margin of at least 10 mm is required.
- **Air intake pocket:** at least 3 mm depth from mouth to rear wall is required (currently 13.2 mm).
- **Extra manual measurement (latest version):** the 14 pin holes are coaxial in both parts and solid around; the 12 STLs have 0 open edges, a single shell and no island starting in mid-air; a wing, horizontal or vertical tail fitted into the wrong slot or backwards stands out at least 1.4 mm, a reversed probe 0.7 mm.
- **Stand angles:** nose 15°, wing bank 19°, post 20° are printed out.

## License

- Code (`kaan.py`): MIT, see `LICENSE`
- Models, renders and other files: CC BY 4.0, see `LICENSE-MODELS`
- The name "KAAN" and the design of the real aircraft belong to their respective rights holders.

---

<a id="turkce"></a>

# TUSAŞ KAAN – 1/72 3D baskı sergi maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Bu, hayran yapımı bir maket. TUSAŞ, SSB veya TSK ile hiçbir bağlantısı yok. Ölçüler ve şekil kamuya açık kaynaklardan (resmi broşür değerleri, basında çıkan ikinci prototip (P1) fotoğrafları) tahminle çıkarıldı. Teknik referans olarak kullanılmamalı.

Bu klasördeki her şey `kaan.py` scriptiyle Blender'da sıfırdan üretilir (bmesh + Exact boolean). Elle düzenlenmiş dosya yoktur.

```
blender --background --factory-startup --python kaan.py -- C:\Users\maket\Desktop\kaan
```

Script her çalıştığında `renksiz_STL/`, `renkli_OBJ/` ve `renkli_GLB/` klasörlerini temizleyip yeniden yazar, `kaan.blend` dosyasını kaydeder ve `.blend1` yedeğini siler. Blender'da dosya açıksa **Dosya → Geri Döndür** ile yenilenir.

## Ölçüler ve kaynaklar

| | Gerçek uçak | Maket (1/72) |
|---|---|---|
| Boy | 20,3 m (broşür) | gövde ve kuyruk 299 mm, burun sondasıyla 321,6 mm |
| Kanat açıklığı | 13,4 m | 186,1 mm |
| Yükseklik (teker yok) | 5 m (takım dahil) | 50,7 mm |

- Ölçüler TUSAŞ broşüründen alındı (20,3 × 13,4 × 5 m, kanat alanı 71,6 m²).
- Biçim ve boya ikinci prototipe (P1, ilk uçuş 24 Aralık 2026) göre. P1'in dört karesine kamera oturtulup (medyan hata 2-5 px, ölçek 13,4 m açıklık) ölçü alındı; sayılar yine tahmindir.

| Burundan (m) | Model | Not |
|---|---|---|
| Dikey kuyruk kök / uç hücum / uç firar | 14,9 / 16,7 / 18,5 | |
| Lüle çıkışı (x, merkezden yana) | 19,3 / 0,98 | fotoğraf 19,1 / 1,15; arada orta koni 20,8 m'de biter |
| Yatay kuyruk firar iç köşe / dış uç | x 21,6 (y 2,85) / y 5,05 | firar kenarı dışa doğru öne kaçık, uç düz |
| Kanat ucu | y 6,7, düz kesik | |
| Burun sondası ucu | -1,57 | |

| Ayrıntı | Nereden |
|---|---|
| Kanopi: tek parça koyu cam, ön üçte birde ince koyu kemer, düz alt kenar, arkada geriye yatık sarı çerçeve | P1 |
| Üstten köşeli hava alığı omuzları | P1 |
| İki kenarı da geriye yatık dikey kuyruk (hücum 37°, firar 16°, 26° dışa yatık) | P1 yan ve ön kareleri |
| Burun altında basık küçük yeşilimsi şişkinlik (0,6 mm), radom arkasında yanlarda ikişer kısa çıkıntı, büyük alıklar. P0'daki IRST ve EO kapağı yok | P1 |
| Boya: kırık beyaz gövde, gri-bej kanat orta kutusu, testere dişli koyu gri radom, sarı-yeşil kanopi çerçevesi, alık dudağı, kanat kökü lekesi, lüle çevresinde dişli dar halka, sırtta bir dikdörtgen ve iki kare kapak, koyu kuyruk ucu, dümen menteşesinde sarı ve koyu gri şerit, ön gövdede koyu altıgen ve dörtgen pencereler, koyu metalik lüleler | P1 |
| Dikey kuyrukta bayrak ve TUS-A001 numarası, iki yanda da kendi tarafından okunur | P1 |

- Kanat üstünde milliyet işareti yok; bakılan üstten karelerde de yok. Kuyruktaki şirket logosu konmadı. P1'de gövdede KAAN yazısı olmadığı için konmadı.
- Ayrıca: ikiz F110 lülesi (petal ve halka çizgileri, kademeli delik, flameholder, türbin hub'ı), düz kanat ve kuyruk uçları, ayrı takılan burun sondası, 0,5 mm kumanda yüzeyi çizgileri, 0,6 × 0,4 mm panel çizgileri, kapalı silah bölmesi ve iniş takımı kapakları, iki kısa burun yanı çıkıntısı, alt yüzde bıçak antenler. Hava alığı cebi 13 mm derin (kontrol: en az 3 mm).

## Klasörler

| Klasör | İçerik |
|---|---|
| `renksiz_STL/` | Baskıya hazır 12 parça. Baskı yönünde ve düz yüzü tablada. Hepsi manifold (açık kenar 0) ve her biri 20 cm'nin altında. |
| `renkli_OBJ/`, `renkli_GLB/` | Aynı parçaların renkli hali, mm ölçeğinde (1 birim = 1 mm). `00_kaan_tamami` dosyası takılmış uçağı standıyla birlikte, sergi duruşunda içerir. |
| `kaan.blend` | Renkli sahne, uçak standda. Görünüm ayarı mm'ye göre: kesme mesafesi 0,5–20000, düz bakış. |
| `render_*.png` | Kontrol görüntüleri: stand (3/4, yan, önden, arka), uçağın üst, alt, ön, yan görünüşleri, burun yakın planı ve parçalar. |

Uçaktaki boya ve işaretler (bayrak, kuyruk numarası) yalnızca renkli dosyalarda ve render'larda var, STL'de yok. Kaidedeki ay-yıldız ve KAAN yazısı ise 0,6 mm kabartma olarak STL'nin içinde. Tek renk baskıdan sonra boyayla ya da çıkartmayla uygulanır.

## Parçalar

| No | Parça | Ölçü (mm) | Nasıl basılır |
|---|---|---|---|
| 01 | Gövde üst-ön (burun + kanopi) | 115,3 × 59,4 × 21 | Kesik yüz tablada |
| 02 | Gövde üst-arka | 168 × 61 × 17 | Kesik yüz tablada |
| 03 | Gövde alt-ön | 137,6 × 59 × 13 | Kesik yüz tablada (karın yukarıda) |
| 04 | Gövde alt-arka (stand yuvası burada) | 150 × 59 × 13 | Kesik yüz tablada |
| 05 / 06 | Kanat sağ / sol | 89 × 73 × 4,4 | Alt yüz tablada |
| 07 / 08 | Dikey kuyruk sağ / sol | 49 × 40 × 3,3 | Dış yüz tablada |
| 09 / 10 | Yatay kuyruk sağ / sol | 69 × 48 × 2,6 | Alt yüz tablada |
| 11 | Stand (kaide + eğik direk + altıgen pim) | 170 × 91 × 75 | Kaide tablada, direk 20° eğik (destek gerekmez) |
| 12 | Burun sondası (burun ucu üstü, çubuk ve yassı pim tek parça) | 35 × 5,5 × 2,2 | Kesik yüz tablada |

Ölçüler her parçayı içine alan en küçük dikdörtgen tabanına göre. Hepsi A1 mini (180 × 180) ve Ender-3 V3 SE tablasına sığar.

Gövde dört parçaya bölündü. Ayırma düzlemi kanadın alt yüzüyle aynı hizada. Üst ve alt yarının enine ek yerleri birbirinden kaydırıldı (üstte burundan 121 mm, altta 139 mm), böylece ekler aynı hizaya gelmez ve gövde daha sağlam olur.

## Baskı ayarları (0,4 mm uç, tek renk filament)

- Katman 0,12–0,16 mm. Kanat ve kuyruk kenarları 0,6 mm kalınlıkta olduğu için ince katman daha iyi sonuç verir.
- Duvar 3 çizgi, dolgu %15–20. Stand için %25 yeterli.
- **Destek yalnız `02_govde_ust_arka` için açık** ([BASKI.md](BASKI.md)), diğer parçalarda gerekmez. Bütün parçalar düz yüzüyle tablada.
- Panel çizgileri 0,6 mm genişlik ve 0,4 mm derinlikte, 0,4 mm uçla çıkar. Daha ince detay bilerek konmadı.
- İlk katman iyi yapışsın, çünkü kanat ve kuyruklar ince ve geniş.

Henüz basılıp denenmedi; geçmeler yalnızca dosya üzerinde kontrol edildi.

## Yapıştırma sırası

Kanat ve kuyrukların her biri yalnız kendi yuvasına, doğru yüzü üstte girer; yuvalardaki kaburga yerleri farklıdır. Tırnak girmiyorsa parça yanlış yerdedir, zorlama.

1. **Pimleri hazırla:** 1,75 mm filamentten **14 adet × 7,5 mm** parça kes. Bunlar gövde parçalarını hizalayan pimler. Delikler 2,1 mm çapında ve her parçada 4 mm derinlikte; pim biraz kısa olduğu için yarılar tam kapanır.
2. **Yatay kuyruklar (09/10):** Tırnak, kuyruk kirişinin altında, üst-arka gövdedeki (02) oluğa girer. Kuyruğu alt-arka gövdenin (04) kirişi üstüne yerleştir. Kanatta olduğu gibi tırnak iki yarı arasında sıkışır.
3. **Kanatlar (05/06):** Kök tırnağı (2,0 mm kalınlık, altı parmaklı) gövde yanındaki yuvaya oturur. Yuva üst-arka gövdenin (02) alt yüzünde açık bir oluktur. Oluktaki ince kaburgalar parmakların arasına girer, tavan da bunlar sayesinde desteksiz basılır. Kanadı alt-arka gövdenin üstüne yerleştir, sonra üst yarıyı kapat. Tırnak iki yarının arasında sıkışır.
4. **Gövdenin alt yarısı:** 03 ve 04'ü uç uca, 2 pimle birleştir (enine ek).
5. **Gövdenin üst yarısı:** 01 ve 02'yi uç uca, 2 pimle birleştir. Burun sondasının (12) yassı pimini 01'in altındaki oluğa yatır; alt yarı kapanınca sıkışır. Kırılırsa uçak sondasız da tamdır, yalnız burnun en ucunda 5 mm'lik üst yarım eksik kalır.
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
- Resmi boy 20,3 m. Makette yatay kuyruk ve kiriş uçları arkaya taştığı için burundan kuyruk ucuna 21,6 m eder.
- Sarı-yeşil alanların ve koyu pencerelerin yeri göz kararıyla.
- Kanat hücum kökü, kanopi arka çerçevesi ve alık ağzında ölçülen farklar 0,3-0,5 m; %2'nin altında ya da tek kareden olduğu için değiştirilmedi.
- Alt yüz boyası ve panel yerleri tahmin.

## Fotoğraf kaynakları

Dosyalar indirilmedi, yalnız bakılarak ölçü alındı.

- NTV/AA, 24 Aralık 2026 ilk uçuş ve taksi kareleri (sol yan, ön, arka, üst arka): https://www.ntv.com.tr/turkiye/galeri-kaanin-yeni-ucusundan-yeni-goruntuler-1757252
- The Aviationist, ikinci prototip taksi testi (sağ üst 3/4): https://theaviationist.com/2026/08/01/second-prototype-kaan-taxi-trials/
- Quwa, P1 uçuş karesi (sağ arka)

## Her çalıştırmada yapılan kontroller

Script sonunda `SONUC: TUM KONTROLLER GECTI` yazar. Hata varsa sebebini listeler.

- **Manifold:** Her parçada açık kenar sayısı 0.
- **Boyut:** Her parça 20 cm'nin altında ve tablaya oturan düz bir yüzü var.
- **Çakışma:** Takılmış durumda parçalar birbirine girmiyor. Bu, stand ve uçak dahil bütün parça çiftleri için kontrol edilir. Yüz yüze temas eden parçalarda Exact boolean yanılabildiği için, şüpheli çıkan sonuç 0,05 mm içe büzülmüş kopyalarla yeniden ölçülür. Eşik 5 mm³.
- **Denge:** Uçak ile stand birlikteyken ağırlık merkezi kaide izdüşümünün içinde. Son çalıştırmada merkezden 0,2 mm sapma çıktı, kaide kenarına en yakın uzaklık 44,9 mm. En az 10 mm pay aranır.
- **Hava alığı cebi:** Ağızdan arka duvara en az 3 mm derinlik aranır (şu an 13,2 mm).
- **Elle yapılan ek ölçüm (son sürüm):** 14 pim deliği iki parçada da aynı eksende ve çevresi dolu; 12 STL'de açık kenar 0, tek kabuk, havada başlayan ada yok; kanat, yatay ve dikey kuyruk yanlış yuvaya ya da ters takılırsa en az 1,4 mm açıkta kalır, ters çevrilen sonda 0,7 mm.
- **Stand açıları:** Burun 15°, kanat eğimi 19°, direk 20° yazdırılır.

## Lisans

- Kod (`kaan.py`): MIT, bkz. `LICENSE`
- Modeller, renderlar ve diğer dosyalar: CC BY 4.0, bkz. `LICENSE-MODELS`
- "KAAN" adı ve gerçek uçağın tasarımı ilgili hak sahiplerine aittir.
