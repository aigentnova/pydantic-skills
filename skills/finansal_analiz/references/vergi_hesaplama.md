# Türkiye Vergi Hesaplama Rehberi

Kurumlar vergisi ve geçici vergi hesaplama detayları.

## 1. Kurumlar Vergisi

### Temel Bilgiler

| Özellik | Değer |
|---------|-------|
| Vergi Oranı | %25 (2024) |
| Beyan Dönemi | 1-30 Nisan |
| Ödeme | Nisan ayı sonuna kadar |
| Yasal Dayanak | 5520 sayılı KVK |

### Matrah Hesaplama Formülü

```
TİCARİ BİLANÇO KARI
(+) Kanunen Kabul Edilmeyen Giderler (KKEG)
(-) Vergiden İstisna Kazançlar
(-) Geçmiş Yıl Zararları (max 5 yıl)
(-) İndirimler ve Teşvikler
(=) KURUMLAR VERGİSİ MATRAHI

Kurumlar Vergisi = Matrah × %25
```

### Vergiden İstisna Kazançlar

| İstisna Türü | Açıklama |
|--------------|----------|
| İştirak Kazançları | Tam mükellef kurumlardan alınan kar payları |
| Yurtdışı İştirak Kazançları | Şartları sağlayan yurtdışı kazançlar |
| Emisyon Primleri | Hisse senedi ihraç primleri |
| Taşınmaz/İştirak Satış Kazancı | %50'si istisna (2 yıl elde tutma şartı) |
| Serbest Bölge Kazançları | Şartlara bağlı istisna |
| Teknoloji Geliştirme Bölgesi | AR-GE kazançları |

### Geçmiş Yıl Zararlarının Mahsubu

- **Süre**: Maksimum 5 yıl geriye
- **Sıralama**: Her yıla ait zarar ayrı gösterilmeli
- **Şart**: Beyannamede beyan edilmiş olmalı
- **Kısıtlama**: Mali kar varsa mahsup edilir

### Örnek Hesaplama

```
Ticari Bilanço Karı:        1.000.000 TL
(+) KKEG:                     150.000 TL
(-) İştirak Kazancı İstisnası: 50.000 TL
(-) Geçmiş Yıl Zararı:        100.000 TL
(-) AR-GE İndirimi:            80.000 TL
────────────────────────────────────────
Kurumlar Vergisi Matrahı:     920.000 TL

Kurumlar Vergisi = 920.000 × 0.25 = 230.000 TL
```

---

## 2. Yurt İçi Asgari Kurumlar Vergisi (2025+)

### Uygulama Başlangıcı
1 Ocak 2025 tarihinden itibaren geçerli.

### Asgari Vergi Hesabı

```
Asgari Kurumlar Vergisi Matrahı = Ticari Kar × Asgari Oran

Eğer Hesaplanan Kurumlar Vergisi < Asgari Kurumlar Vergisi:
    Ödenecek Vergi = Asgari Kurumlar Vergisi
```

### Muafiyetler

| Durum | Muafiyet Süresi |
|-------|-----------------|
| Yeni kurulan şirketler | İlk 3 hesap dönemi |
| 2023'te kurulan | 2025'te muaf |
| 2024'te kurulan | 2025-2026 muaf |
| 2025'te kurulan | 2025-2026-2027 muaf |

---

## 3. Geçici Vergi

### Temel Bilgiler

| Özellik | Kurumlar | Gelir (Ticari) |
|---------|----------|----------------|
| Oran | %25 | %15 (ilk dilim) |
| Dönem Sayısı | 3 | 3 |
| 4. Dönem | KALDIRILDI | KALDIRILDI |

### 2024 Yılı Geçici Vergi Takvimi

| Dönem | Kapsadığı Aylar | Beyan Tarihi | Ödeme Tarihi |
|-------|-----------------|--------------|--------------|
| 1. Dönem | Ocak-Şubat-Mart | 17 Mayıs | 17 Mayıs |
| 2. Dönem | Nisan-Mayıs-Haziran | 17 Ağustos | 17 Ağustos |
| 3. Dönem | Temmuz-Ağustos-Eylül | 17 Kasım | 17 Kasım |
| 4. Dönem | KALDIRILDI (2022) | - | - |

### Geçici Vergi Hesaplama

```
Dönem Karı (Kümülatif)
(+) KKEG
(-) İstisnalar
(-) Geçmiş Yıl Zararları
(=) Geçici Vergi Matrahı

Hesaplanan Geçici Vergi = Matrah × %25
(-) Önceki Dönemlerde Ödenen Geçici Vergi
(=) Ödenecek Geçici Vergi
```

### Örnek: 2. Dönem Hesaplama

```
1. Dönem Karı:     100.000 TL → Ödenen GV: 25.000 TL
2. Dönem Kümülatif Kar: 250.000 TL

2. Dönem Hesaplama:
Kümülatif Kar:         250.000 TL
(+) Kümülatif KKEG:     30.000 TL
(=) Matrah:            280.000 TL

Hesaplanan GV = 280.000 × 0.25 = 70.000 TL
(-) Önceki Ödenen:               25.000 TL
(=) 2. Dönem Ödenecek:           45.000 TL
```

### Geçici Verginin Mahsubu

Yıl sonunda:
- **Kurumlar Vergisi Mükellefleri**: Nisan ayında verilen Kurumlar Vergisi Beyannamesinden mahsup
- **Gelir Vergisi Mükellefleri**: Mart ayında verilen Gelir Vergisi Beyannamesinden mahsup

---

## 4. Stopaj (Tevkifat) Oranları

### Gelir Vergisi Stopajı

| Gelir Türü | Oran |
|------------|------|
| Ücret | %15-40 (dilime göre) |
| Serbest Meslek | %20 |
| Kira (Gayrimenkul) | %20 |
| Mevduat Faizi | %15 |
| Repo Faizi | %15 |
| Kar Payı (Temettü) | %10 |

### Kurumlar Vergisi Stopajı

| Gelir Türü | Oran |
|------------|------|
| Kar Payı Dağıtımı | %10 |
| Yabancılara Ödenen Hizmet | %20 |
| Yurt Dışı İştirak Kazancı | %0 (şartlara bağlı) |

---

## 5. Vergi İndirimi (%5)

### Şartlar

1. İndirimin hesaplanacağı beyannamenin verildiği tarih itibarıyla vergi aslı ve cezası bulunmamalı
2. İndirimin hesaplanacağı beyannamenin ait olduğu yıl ile bu yıldan önceki son iki yıla ait tüm beyannamelerin zamanında verilmiş olması
3. Belirtilen süre içinde haklarında beyana tabi vergi türleri itibarıyla ikmalen, re'sen veya idarece yapılmış bir tarhiyat bulunmaması

### Hesaplama

```
Hesaplanan Kurumlar Vergisi:  230.000 TL
Vergi İndirimi (%5):           11.500 TL
Ödenecek Kurumlar Vergisi:    218.500 TL
```

---

## 6. 2024 Yılı Vergi Oranları Özeti

| Vergi Türü | Oran |
|------------|------|
| Kurumlar Vergisi | %25 |
| Geçici Vergi (Kurumlar) | %25 |
| Gelir Vergisi | %15-40 |
| KDV (Genel) | %20 |
| KDV (İndirimli) | %1, %10 |
| Damga Vergisi | Binde 9.48 |

---

## 7. Beyanname Türleri ve Dönemleri

| Beyanname | Dönem | Beyan Tarihi |
|-----------|-------|--------------|
| Kurumlar Vergisi | Yıllık | 1-30 Nisan |
| Kurum Geçici Vergi | 3 aylık | Takip eden 2. ayın 17'si |
| KDV | Aylık | Takip eden ayın 28'i |
| Muhtasar | Aylık/3 aylık | Takip eden ayın 26'sı |
| Ba-Bs | Aylık | Takip eden ayın son günü |

---

## 8. Önemli Hatırlatmalar

1. **Enflasyon Düzeltmesi**: 31.12.2024 itibarıyla zorunlu
2. **E-Fatura/E-Arşiv**: Zorunlu mükelleflerde kullanılması gerekli
3. **Transfer Fiyatlandırması**: İlişkili kişilerle yapılan işlemlerde emsallere uygunluk
4. **Örtülü Sermaye**: Ortaklara borçların özkaynağın 3 katını aşan kısmı
5. **Belgesiz Giderler**: Fatura/fiş olmayan giderler KKEG
