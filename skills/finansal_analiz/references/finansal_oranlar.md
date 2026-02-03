# Finansal Oran Analizi Rehberi

Mizan ve bilanço verilerinden finansal oran hesaplama ve yorumlama.

## 1. Likidite Oranları

İşletmenin kısa vadeli borçlarını ödeme gücünü ölçer.

### 1.1 Cari Oran

```
Cari Oran = Dönen Varlıklar / Kısa Vadeli Yabancı Kaynaklar

Hesap Kodları:
- Dönen Varlıklar: 100-199 arası toplamı
- KVYK: 300-399 arası toplamı
```

| Değer | Yorum |
|-------|-------|
| < 1.0 | Kritik - Borç ödeme güçlüğü |
| 1.0 - 1.5 | Zayıf - Risk altında |
| 1.5 - 2.0 | Kabul edilebilir |
| ≥ 2.0 | İyi - Sağlıklı likidite |
| > 3.0 | Dikkat - Atıl kaynak olabilir |

### 1.2 Asit-Test Oranı (Likidite Oranı)

```
Asit-Test Oranı = (Dönen Varlıklar - Stoklar) / KVYK

Hesap Kodları:
- Dönen Varlıklar: 100-199 toplamı
- Stoklar: 150-159 toplamı
- KVYK: 300-399 toplamı
```

| Değer | Yorum |
|-------|-------|
| < 0.5 | Kritik |
| 0.5 - 0.8 | Zayıf |
| 0.8 - 1.0 | Kabul edilebilir |
| ≥ 1.0 | İyi |

### 1.3 Nakit Oranı

```
Nakit Oranı = Hazır Değerler / KVYK

Hesap Kodları:
- Hazır Değerler: 100-108 toplamı
- KVYK: 300-399 toplamı
```

| Değer | Yorum |
|-------|-------|
| < 0.10 | Kritik - Nakit sıkıntısı |
| 0.10 - 0.20 | Zayıf |
| ≥ 0.20 | Yeterli |
| > 0.40 | Atıl nakit olabilir |

### 1.4 Net İşletme Sermayesi

```
Net İşletme Sermayesi = Dönen Varlıklar - KVYK

Pozitif: Sağlıklı işletme sermayesi
Negatif: Borç ödeme sorunu riski
```

---

## 2. Mali Yapı Oranları

İşletmenin finansman yapısını ve borçluluk durumunu ölçer.

### 2.1 Borç Oranı (Kaldıraç)

```
Borç Oranı = Toplam Borçlar / Toplam Aktif

Hesap Kodları:
- Toplam Borçlar: 300-499 toplamı
- Toplam Aktif: 100-299 toplamı
```

| Değer | Yorum |
|-------|-------|
| < 0.40 | Düşük kaldıraç - Güvenli |
| 0.40 - 0.60 | Normal |
| 0.60 - 0.80 | Yüksek borçluluk |
| > 0.80 | Çok riskli |

### 2.2 Öz Kaynak Oranı

```
Öz Kaynak Oranı = Öz Kaynaklar / Toplam Pasif

Hesap Kodları:
- Öz Kaynaklar: 500-599 toplamı
- Toplam Pasif: 300-599 toplamı
```

| Değer | Yorum |
|-------|-------|
| < 0.20 | Çok düşük - Riskli |
| 0.20 - 0.40 | Düşük |
| 0.40 - 0.60 | Normal |
| > 0.60 | Güçlü öz kaynak |

### 2.3 Borç/Öz Kaynak Oranı

```
Borç/Öz Kaynak = Toplam Borçlar / Öz Kaynaklar

Hesap Kodları:
- Toplam Borçlar: 300-499 toplamı
- Öz Kaynaklar: 500-599 toplamı
```

| Değer | Yorum |
|-------|-------|
| < 1.0 | Öz kaynak ağırlıklı |
| 1.0 - 2.0 | Dengeli |
| > 2.0 | Borç ağırlıklı - Riskli |

### 2.4 Kısa Vadeli Borç Oranı

```
KV Borç Oranı = KVYK / Toplam Borçlar

Hesap Kodları:
- KVYK: 300-399 toplamı
- Toplam Borçlar: 300-499 toplamı
```

| Değer | Yorum |
|-------|-------|
| < 0.50 | Uzun vadeli ağırlıklı |
| 0.50 - 0.70 | Normal |
| > 0.70 | Kısa vade ağırlıklı - Baskı |

---

## 3. Karlılık Oranları

İşletmenin kar elde etme gücünü ölçer.

### 3.1 Brüt Kar Marjı

```
Brüt Kar Marjı = (Brüt Satış Karı / Net Satışlar) × 100

Hesap Kodları:
- Brüt Satış Karı = Net Satışlar - SMM
- Net Satışlar = 600+601+602 - (610+611+612)
- SMM = 620+621+622+623
```

| Sektör | Tipik Değer |
|--------|-------------|
| Perakende | %15-25 |
| Üretim | %20-35 |
| Hizmet | %40-60 |

### 3.2 Faaliyet Kar Marjı

```
Faaliyet Kar Marjı = (Faaliyet Karı / Net Satışlar) × 100

Hesap Kodları:
- Faaliyet Karı = Brüt Kar - (630+631+632)
```

### 3.3 Net Kar Marjı

```
Net Kar Marjı = (Dönem Net Karı / Net Satışlar) × 100

Hesap Kodları:
- Dönem Net Karı: 590 veya 692
```

| Değer | Yorum |
|-------|-------|
| < 0 | Zarar |
| 0 - 5% | Düşük karlılık |
| 5 - 10% | Normal |
| > 10% | İyi karlılık |

### 3.4 Öz Kaynak Karlılığı (ROE)

```
ROE = (Dönem Net Karı / Öz Kaynaklar) × 100

Hesap Kodları:
- Dönem Net Karı: 590
- Öz Kaynaklar: 500-599 toplamı
```

| Değer | Yorum |
|-------|-------|
| < 10% | Düşük |
| 10 - 20% | Normal |
| > 20% | İyi |

### 3.5 Aktif Karlılığı (ROA)

```
ROA = (Dönem Net Karı / Toplam Aktif) × 100

Hesap Kodları:
- Dönem Net Karı: 590
- Toplam Aktif: 100-299 toplamı
```

---

## 4. Faaliyet (Verimlilik) Oranları

İşletmenin varlıklarını ne kadar etkin kullandığını ölçer.

### 4.1 Stok Devir Hızı

```
Stok Devir Hızı = SMM / Ortalama Stok

Ortalama Stok = (Dönem Başı Stok + Dönem Sonu Stok) / 2

Stok Devir Süresi (gün) = 365 / Stok Devir Hızı
```

| Sektör | Tipik Devir |
|--------|-------------|
| Gıda | 12-24 kez/yıl |
| Tekstil | 4-8 kez/yıl |
| Makine | 2-4 kez/yıl |

### 4.2 Alacak Devir Hızı

```
Alacak Devir Hızı = Net Satışlar / Ortalama Ticari Alacaklar

Alacak Tahsil Süresi (gün) = 365 / Alacak Devir Hızı
```

| Değer | Yorum |
|-------|-------|
| > 45 gün | Uzun - Tahsilat sorunu |
| 30-45 gün | Normal |
| < 30 gün | Hızlı tahsilat |

### 4.3 Borç Ödeme Hızı

```
Borç Devir Hızı = SMM / Ortalama Ticari Borçlar

Borç Ödeme Süresi (gün) = 365 / Borç Devir Hızı
```

### 4.4 Aktif Devir Hızı

```
Aktif Devir Hızı = Net Satışlar / Toplam Aktif
```

| Değer | Yorum |
|-------|-------|
| < 1.0 | Düşük verimlilik |
| 1.0 - 2.0 | Normal |
| > 2.0 | Yüksek verimlilik |

### 4.5 Nakit Dönüşüm Süresi

```
Nakit Dönüşüm Süresi = Stok Devir Süresi + Alacak Tahsil Süresi - Borç Ödeme Süresi
```

---

## 5. Oran Analizi Şablonu

### Örnek Mizan Verisi ile Hesaplama

```
Veriler:
- Dönen Varlıklar: 5.000.000 TL
- Stoklar: 1.500.000 TL
- Hazır Değerler: 800.000 TL
- KVYK: 2.500.000 TL
- Uzun Vadeli Borçlar: 1.000.000 TL
- Öz Kaynaklar: 3.000.000 TL
- Net Satışlar: 12.000.000 TL
- Dönem Net Karı: 600.000 TL

Hesaplamalar:
1. Cari Oran = 5.000.000 / 2.500.000 = 2.0 ✓ İyi
2. Asit-Test = (5.000.000 - 1.500.000) / 2.500.000 = 1.4 ✓ İyi
3. Nakit Oranı = 800.000 / 2.500.000 = 0.32 ✓ Yeterli
4. Borç Oranı = 3.500.000 / 6.500.000 = 0.54 ✓ Normal
5. Öz Kaynak Oranı = 3.000.000 / 6.500.000 = 0.46 ✓ Normal
6. ROE = 600.000 / 3.000.000 = %20 ✓ İyi
7. ROA = 600.000 / 6.500.000 = %9.2 ✓ İyi
```

---

## 6. Sektörel Karşılaştırma Değerleri

### İmalat Sektörü

| Oran | İdeal Değer |
|------|-------------|
| Cari Oran | 1.5 - 2.5 |
| Asit-Test | 1.0 - 1.5 |
| Borç Oranı | 0.4 - 0.6 |
| Net Kar Marjı | %5 - 15 |
| ROE | %15 - 25 |

### Ticaret Sektörü

| Oran | İdeal Değer |
|------|-------------|
| Cari Oran | 1.2 - 2.0 |
| Asit-Test | 0.8 - 1.2 |
| Borç Oranı | 0.5 - 0.7 |
| Net Kar Marjı | %2 - 8 |
| ROE | %10 - 20 |

### Hizmet Sektörü

| Oran | İdeal Değer |
|------|-------------|
| Cari Oran | 1.0 - 1.5 |
| Asit-Test | 0.9 - 1.3 |
| Borç Oranı | 0.3 - 0.5 |
| Net Kar Marjı | %10 - 25 |
| ROE | %20 - 35 |

---

## 7. Uyarı İşaretleri

### Kritik Durumlar

| Gösterge | Uyarı Seviyesi |
|----------|----------------|
| Cari Oran < 1.0 | ⚠️ Borç ödeme riski |
| Nakit Oranı < 0.10 | ⚠️ Nakit krizi |
| Borç/Öz Kaynak > 3.0 | ⚠️ Aşırı kaldıraç |
| Net Kar Marjı < 0 | ⚠️ Zarar durumu |
| Alacak Tahsil > 90 gün | ⚠️ Tahsilat sorunu |

### Trend Analizi

- Oranları en az 3 dönem karşılaştır
- Düşüş trendi varsa nedenini araştır
- Sektör ortalamalarıyla kıyasla
