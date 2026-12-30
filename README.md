# ⚡ ÇİFT MOTORLU ELEKTRİKLİ ARAÇ – ELEKTRONİK DİFERANSİYEL SİMÜLATÖRÜ

<div align="center">

### Ackermann Geometrisi ve Bağımsız Elektrik Motoru Kontrolü

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Project](https://img.shields.io/badge/Project-Engineering%20Simulation-success)](#)

**🚀 CANLI UYGULAMA:** https://pm3zddpenrtpoxtqdnibyd.streamlit.app/

</div>

---

## 📌 1. PROJE HAKKINDA

Bu proje, iki bağımsız elektrik motoruyla tahrik edilen elektrikli araçlarda elektronik diferansiyel sisteminin çalışma prensibini incelemek ve simülasyon ortamında göstermek amacıyla geliştirilmiştir.

Geleneksel mekanik diferansiyel sistemlerinde viraj sırasında iç ve dış tekerleklerin farklı hızlarda dönmesi mekanik bir düzenek tarafından sağlanır. Bağımsız motorlu elektrikli araçlarda ise bu hız farkı, elektronik kontrol algoritmaları aracılığıyla motorların ayrı ayrı yönetilmesiyle gerçekleştirilebilir.

Geliştirilen simülatör, Ackermann direksiyon geometrisini temel alarak viraj sırasında iç ve dış tekerleklerin izlemesi gereken yolları, doğrusal hızlarını ve motor devirlerini hesaplamaya yönelik matematiksel modeli sunmaktadır.

Proje; elektrikli taşıt teknolojileri, araç dinamiği, matematiksel modelleme ve elektronik diferansiyel konularını bir araya getiren eğitim amaçlı bir mühendislik çalışmasıdır.

## 🎯 2. PROJENİN AMACI

Projenin temel amaçları:

- Elektronik diferansiyel sisteminin çalışma mantığını açıklamak.
- Viraj geometrisini matematiksel olarak modellemek.
- İç ve dış tekerlek hızlarını hesaplamak.
- Ackermann direksiyon geometrisini incelemek.
- Bağımsız elektrik motorlarının devir farklılıklarını belirlemek.
- Motor RPM hesaplamalarını gerçekleştirmek.
- Araç parametrelerinin sistem üzerindeki etkilerini incelemek.
- Hesaplama sonuçlarını kullanıcıya anlaşılır biçimde sunmak.
- Elektrikli araçlarda bağımsız motor kontrolünün önemini göstermek.

## ⚙️ 3. ELEKTRONİK DİFERANSİYEL NEDİR?

Araç viraj alırken iç ve dış tekerlekler farklı uzunlukta yollar izler.

Virajın merkezine yakın olan iç tekerlek daha kısa, dış tekerlek ise daha uzun bir yol kat eder.

Bu nedenle ideal kaymasız yuvarlanma koşulunda dış tekerleğin doğrusal hızı iç tekerleğin hızından büyük olmalıdır.

Çift motorlu elektrikli araçlarda sağ ve sol tekerlekler ayrı elektrik motorlarıyla tahrik edilebilir. Elektronik diferansiyel sistemi, bu motorların hızlarını birbirinden bağımsız yöneterek viraj geometrisine uygun hız farkını oluşturmayı amaçlar.

**Sistemin temel çalışma mantığı:**

- Düz gidişte sağ ve sol tekerleklerin hedef hızları eşittir.
- Virajda dış tekerlek daha hızlı döner.
- İç tekerlek daha düşük hızda döner.
- Motor devirleri viraj geometrisine göre ayrı ayrı hesaplanır.
- Elektronik kontrol sistemi hedef motor hızlarını belirleyebilir.

## 🔄 4. SİSTEMİN ÇALIŞMA PRENSİBİ

Sistemin hesaplama süreci aşağıdaki aşamalardan oluşmaktadır:

| Aşama | İşlem |
|---|---|
| 1 | Araç ve sürüş parametreleri alınır. |
| 2 | Direksiyon açısına göre viraj yarıçapı hesaplanır. |
| 3 | İç ve dış tekerlek yol yarıçapları belirlenir. |
| 4 | Tekerleklerin doğrusal hızları hesaplanır. |
| 5 | Tekerlek açısal hızları belirlenir. |
| 6 | Redüksiyon oranıyla motor RPM değerleri hesaplanır. |
| 7 | Hesaplama sonuçları değerlendirilir ve görselleştirilir. |

### Sistem veri akışı

Araç Parametreleri → Viraj Geometrisi → İç/Dış Tekerlek Yarıçapları → Tekerlek Hızları → Tekerlek Devirleri → Motor RPM Hesabı → Sonuçların Görselleştirilmesi

## 📐 5. MATEMATİKSEL MODEL

Proje kapsamında Ackermann geometrisi ve düşük hızlı kaymasız yuvarlanma yaklaşımı kullanılmaktadır.

### 5.1. Viraj yarıçapı

Arka aks orta noktasının izlediği yolun yarıçapı:

R = L / tan(δ)

Burada:

- R: Viraj yarıçapı (m)
- L: Dingil mesafesi (m)
- δ: Eşdeğer direksiyon açısı

### 5.2. İç ve dış tekerlek yarıçapları

R(iç) = R - w/2

R(dış) = R + w/2

Burada:

- w: İz genişliği (m)
- R(iç): İç tekerlek yol yarıçapı
- R(dış): Dış tekerlek yol yarıçapı

### 5.3. Ackermann direksiyon açıları

δ(iç) = arctan[L / (R - w/2)]

δ(dış) = arctan[L / (R + w/2)]

İdeal Ackermann geometrisinde iç tekerleğin direksiyon açısı dış tekerleğin direksiyon açısından büyüktür.

### 5.4. Tekerlek doğrusal hızları

v(iç) = v × (R - w/2) / R

v(dış) = v × (R + w/2) / R

Burada v, arka aks orta noktasının doğrusal hızıdır.

### 5.5. Tekerlek açısal hızı

ω = v / r

- ω: Açısal hız (rad/s)
- v: Doğrusal hız (m/s)
- r: Tekerlek etkin yarıçapı (m)

Tekerlek RPM hesabı:

RPM(tekerlek) = (60 × v) / (2π × r)

### 5.6. Motor RPM hesabı

RPM(motor) = (60 × v(tekerlek) × i) / (2π × r)

Burada:

- i: Redüksiyon oranı
- r: Tekerlek etkin yarıçapı
- v(tekerlek): Tekerleğin doğrusal hızı

Araç hızı km/h olarak verilmişse:

v(m/s) = v(km/h) / 3.6

### 5.7. Motor torku

Toplam tekerlek çekiş kuvveti biliniyorsa:

T(tekerlek) = F(x) × r

Motor torku yaklaşık olarak:

T(motor) = T(tekerlek) / (i × η)

Burada:

- F(x): Çekiş kuvveti (N)
- r: Tekerlek etkin yarıçapı (m)
- i: Redüksiyon oranı
- η: Aktarma verimi

Virajdaki yanal ivme:

a(y) = v² / R

Motor torkunun belirlenmesi için araç kütlesi, motor özellikleri, yol dirençleri ve yük transferi gibi ek parametreler gereklidir.

## 🧾 6. GİRDİLER VE ÇIKTILAR

### Kullanılan temel girdiler

| Parametre | Sembol | Birim |
|---|---|---|
| İz genişliği | w | m |
| Dingil mesafesi | L | m |
| Direksiyon açısı | δ | Derece |
| Araç hızı | v | m/s veya km/h |
| Tekerlek etkin yarıçapı | r | m |
| Redüksiyon oranı | i | - |
| Aktarma verimi | η | - |

### Hesaplama çıktıları

- Viraj yarıçapı
- İç tekerlek yol yarıçapı
- Dış tekerlek yol yarıçapı
- İç tekerlek doğrusal hızı
- Dış tekerlek doğrusal hızı
- Tekerlek açısal hızları
- Tekerlek RPM değerleri
- Motor RPM değerleri
- Gerekli parametreler mevcutsa motor torku
- Tanımlı motor limitlerine göre değerlendirme

## 🧮 7. ÖRNEK HESAPLAMA

Örnek araç parametreleri:

| Parametre | Değer |
|---|---:|
| İz genişliği | 1,55 m |
| Dingil mesafesi | 2,70 m |
| Direksiyon açısı | 15° |
| Araç hızı | 30 km/h |

Araç hızının dönüşümü:

v = 30 / 3.6 = 8,333 m/s

Viraj yarıçapı:

R = 2,70 / tan(15°)

R ≈ 10,08 m

İç tekerlek hızı:

v(iç) = 8,333 × (10,08 - 0,775) / 10,08

v(iç) ≈ 7,692 m/s

Dış tekerlek hızı:

v(dış) = 8,333 × (10,08 + 0,775) / 10,08

v(dış) ≈ 8,974 m/s

### Hesaplama sonuçları

| Hesaplama | Sonuç |
|---|---:|
| Viraj yarıçapı | 10,08 m |
| Araç hızı | 8,333 m/s |
| İç tekerlek hızı | 7,692 m/s |
| Dış tekerlek hızı | 8,974 m/s |
| İç/dış hız oranı | 0,8572 |

Bu örnek geometrik hız hesaplamasını göstermektedir. Motor RPM değerlerinin hesaplanabilmesi için tekerlek etkin yarıçapı ve redüksiyon oranı gereklidir.

## 🛠️ 8. KULLANILAN TEKNOLOJİLER

| Teknoloji | Kullanım amacı |
|---|---|
| Python | Programlama dili |
| Streamlit | Web tabanlı simülasyon arayüzü |
| Matematiksel modelleme | Araç geometrisi ve hız hesaplamaları |
| Veri görselleştirme | Sonuçların kullanıcıya sunulması |

## 💻 9. KURULUM VE ÇALIŞTIRMA

Projeyi yerel bilgisayarda çalıştırmak için Python kurulu olmalıdır.

**1. Depoyu klonlayın:**

`git clone <GITHUB_REPOSITORY_URL>`

**2. Proje klasörüne girin:**

`cd <REPOSITORY_FOLDER>`

**3. Gerekli kütüphaneleri yükleyin:**

`pip install -r requirements.txt`

**4. Uygulamayı başlatın:**

`streamlit run app.py`

Uygulama başlatıldığında terminalde gösterilen yerel adres tarayıcı üzerinden açılabilir.

## 📁 10. PROJE DOSYA YAPISI

Projenin temel dosya yapısı:

- app.py: Streamlit uygulamasının ana dosyası.
- requirements.txt: Python bağımlılıklarını içerir.
- README.md: Proje dokümantasyon dosyası.
- README.pdf: Proje raporu veya PDF dokümantasyonu.

## 🧪 11. TEST VE DOĞRULAMA

Aşağıdaki senaryolar modelin doğrulanması için önerilmektedir.

| Test | Direksiyon Açısı | Araç Hızı | Beklenen Sonuç |
|---|---:|---:|---|
| 1 | 0° | 30 km/h | İç ve dış hızlar eşit olmalı |
| 2 | 5° | 20 km/h | Dış tekerlek daha hızlı olmalı |
| 3 | 10° | 30 km/h | Tekerlek hız farkı oluşmalı |
| 4 | 15° | 40 km/h | Motor devir limitleri kontrol edilmeli |
| 5 | 25° | 50 km/h | Geometri geçerliliği kontrol edilmeli |

Bu tablo önerilen test planıdır. Testlerin tamamının gerçekleştirildiği anlamına gelmez.

### Ek doğrulama önerileri

- Negatif direksiyon açısıyla ters yönlü viraj kontrolü.
- Düşük hızlarda hesaplama kontrolü.
- Yüksek hızlarda motor limit kontrolü.
- Geçersiz veya eksik parametrelerin kontrolü.
- Hesaplama sonuçlarının bağımsız hesaplamalarla karşılaştırılması.

## ⚠️ 12. VARSAYIMLAR VE SINIRLAMALAR

- Lastik kayması ve deformasyonu temel modelde ihmal edilmektedir.
- Model düşük hızlı kaymasız yuvarlanma yaklaşımına dayanmaktadır.
- Basitleştirilmiş bisiklet modeli gerçek araç dinamiğinin bütün ayrıntılarını temsil etmez.
- Motor torku için ek araç ve motor parametreleri gereklidir.
- Yanal yük transferi için ağırlık merkezi ve süspansiyon bilgileri gereklidir.
- Batarya ve inverter limitleri ayrıca değerlendirilmelidir.
- Gerçek araç uygulaması için ek güvenlik ve doğrulama çalışmaları gereklidir.

Simülasyon sonuçları doğrudan gerçek araçta güvenlik-kritik motor kontrolü amacıyla kullanılmamalıdır.

## 🚀 13. GELİŞTİRME YOL HARİTASI

- [ ] Gerçek araç parametrelerinin eklenmesi.
- [ ] Motor teknik verilerinin tanımlanması.
- [ ] Sağ ve sol motorun ayrı modellenmesi.
- [ ] Motor tork dağıtım algoritmasının geliştirilmesi.
- [ ] Yanal yük transferi modelinin geliştirilmesi.
- [ ] Motor RPM ve güç limitlerinin kontrol edilmesi.
- [ ] Farklı viraj senaryolarının test edilmesi.
- [ ] Hesaplama doğrulama testlerinin eklenmesi.
- [ ] Simülasyon ekran görüntülerinin eklenmesi.
- [ ] Sensör ve motor sürücü entegrasyonunun araştırılması.

## 🤝 14. KATKIDA BULUNMA

Projeye katkıda bulunmak isteyen geliştiriciler:

1. Depoyu Fork edebilir.
2. Yeni bir geliştirme dalı oluşturabilir.
3. Değişikliklerini gerçekleştirebilir.
4. Uygun testleri yapabilir.
5. Pull Request gönderebilir.

Matematiksel modelleme, elektrikli araç teknolojileri, araç dinamiği ve yazılım geliştirme alanlarındaki katkılar değerlidir.

## 👨‍🎓 15. PROJE EKİBİ

**Proje:** 5.4

**Program:** Hibrit ve Elektrikli Taşıtlar Teknolojisi

**Kurum:** Gemlik Asım Kocabıyık Meslek Yüksekokulu

| Görev | İsim |
|---|---|
| Proje hazırlayan | Kemal Akyüz |
| Proje hazırlayan | Samed Bulut |
| Ders hocası | Ahmet Karaküçük |

## 📚 16. KAYNAKLAR

- Proje teknik raporu ve kullanım dokümantasyonu.
- Ackermann direksiyon geometrisi.
- Python Resmî Dokümantasyonu: https://docs.python.org/
- Streamlit Resmî Dokümantasyonu: https://docs.streamlit.io/
- GitHub Dokümantasyonu: https://docs.github.com/

## 📄 17. LİSANS

Bu projeye ait lisans koşulları ayrıca tanımlanmamıştır. Kullanım, değiştirme ve yeniden dağıtım koşulları için proje sahiplerinin uygun lisans türünü belirleyerek depoya LICENSE dosyası eklemesi önerilir.

---

<div align="center">

# ⚡ ÇİFT MOTORLU ELEKTRİKLİ ARAÇ
## ELEKTRONİK DİFERANSİYEL SİMÜLATÖRÜ

**Elektrikli taşıt teknolojileri için matematiksel modelleme ve simülasyon çalışması.**

🚀 https://pm3zddpenrtpoxtqdnibyd.streamlit.app/

</div>
