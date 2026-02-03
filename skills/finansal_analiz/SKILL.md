---
name: finansal_analiz
description: Türk muhasebe sistemi, mizan analizi, vergi beyannameleri ve finansal oran hesaplamaları. Kurumlar vergisi, geçici vergi, KKEG ve tek düzen hesap planı konularında yardım sağlar.
version: 1.0.0
author: Workshop Team
---

# Türk Finansal Mizan Skill

Türk muhasebe sistemine göre mizan analizi, vergi hesaplamaları ve finansal oran analizleri yapan kapsamlı bir skill.

## Ne Zaman Kullanılır

- Kullanıcı mizan analizi istediğinde
- Kurumlar vergisi veya geçici vergi hesaplaması gerektiğinde
- Tek düzen hesap planı hakkında soru sorulduğunda
- Finansal oran analizi (likidite, karlılık vb.) istendiğinde
- KKEG (Kanunen Kabul Edilmeyen Giderler) hakkında bilgi istendiğinde
- Aktif/Pasif hesap sınıflandırması sorulduğunda
- Bilanço veya gelir tablosu analizi yapılacağında

## Temel Kavramlar

### Tek Düzen Hesap Planı Yapısı

| Sınıf | Kod Aralığı | Açıklama | Bilanço Tarafı |
|-------|-------------|----------|----------------|
| 1 | 100-199 | Dönen Varlıklar | AKTİF |
| 2 | 200-299 | Duran Varlıklar | AKTİF |
| 3 | 300-399 | Kısa Vadeli Yabancı Kaynaklar | PASİF |
| 4 | 400-499 | Uzun Vadeli Yabancı Kaynaklar | PASİF |
| 5 | 500-599 | Öz Kaynaklar | PASİF |
| 6 | 600-699 | Gelir Tablosu Hesapları | - |
| 7 | 700-799 | Maliyet Hesapları | - |

### Aktif ve Pasif Hesap Kuralları

**Aktif Hesaplar (1-2 sınıfları):**
- Borç kalanı verirler
- Artışlar BORÇ tarafına yazılır
- Azalışlar ALACAK tarafına yazılır

**Pasif Hesaplar (3-4-5 sınıfları):**
- Alacak kalanı verirler
- Artışlar ALACAK tarafına yazılır
- Azalışlar BORÇ tarafına yazılır

**Düzenleyici Hesaplar (-):**
- Aktifi düzenleyici: 103, 122, 129, 257, 268 vb.
- Pasifi düzenleyici: 308, 322, 501, 580, 591 vb.
- Bulundukları grupta EKSİ değer olarak gösterilirler

## Mevcut İşlemler

### 1. Mizan Analizi
- Hesap bakiyelerini kontrol etme
- Borç-Alacak dengesini doğrulama
- Hesap sınıflandırması yapma

### 2. Vergi Hesaplamaları
- Kurumlar vergisi matrah hesaplama
- Geçici vergi hesaplama
- KKEG tespiti ve ekleme

### 3. Finansal Oran Analizi
- Likidite oranları (Cari, Asit-Test, Nakit)
- Karlılık oranları
- Borçlanma oranları

### 4. Beyanname Hazırlık Desteği
- Kurumlar vergisi beyannamesi
- Geçici vergi beyannamesi (3 dönem)

## Talimatlar

### Mizan Verisi Analiz Etme

Kullanıcı mizan verisi paylaştığında:

1. **Hesap kodlarını tanımla**: Her satırdaki hesap kodunu tek düzen hesap planına göre eşle
2. **Sınıflandır**: Aktif mi, Pasif mi, Gelir/Gider mi belirle
3. **Bakiye kontrolü yap**: Borç toplamı = Alacak toplamı olmalı
4. **Düzenleyici hesapları işaretle**: (-) ile gösterilen hesapları not et

### Kurumlar Vergisi Hesaplama

```
Mali Kar = Ticari Kar + KKEG - İstisnalar - İndirimler - Geçmiş Yıl Zararları

Kurumlar Vergisi = Mali Kar × %25

Yurt İçi Asgari Kurumlar Vergisi (2025'ten itibaren):
- İlk 3 yıl muaf (yeni kurulan şirketler)
- Hesaplanan vergi < Asgari vergi ise fark ödenir
```

### Geçici Vergi Dönemleri (2024)

| Dönem | Aylar | Beyan Tarihi | Ödeme Tarihi |
|-------|-------|--------------|--------------|
| 1. Dönem | Ocak-Şubat-Mart | 17 Mayıs | 17 Mayıs |
| 2. Dönem | Nisan-Mayıs-Haziran | 17 Ağustos | 17 Ağustos |
| 3. Dönem | Temmuz-Ağustos-Eylül | 17 Kasım | 17 Kasım |
| 4. Dönem | KALDIRILDI (2022) | - | - |

**Geçici Vergi Oranı:** %25 (Kurumlar için)

### Finansal Oran Formülleri

**Likidite Oranları:**
```
Cari Oran = Dönen Varlıklar / Kısa Vadeli Yabancı Kaynaklar
(İdeal: ≥ 2.0)

Asit-Test Oranı = (Dönen Varlıklar - Stoklar) / KVYK
(İdeal: ≥ 1.0)

Nakit Oranı = Hazır Değerler / KVYK
(İdeal: ≥ 0.20)
```

**Mali Yapı Oranları:**
```
Borç Oranı = Toplam Borçlar / Toplam Aktif
Öz Kaynak Oranı = Öz Kaynaklar / Toplam Pasif
```

## Kaynaklar

Detaylı bilgi için aşağıdaki referans dosyalarını oku:

- `references/hesap_plani.md` - Tam tek düzen hesap planı listesi (100-799)
- `references/vergi_hesaplama.md` - Kurumlar ve geçici vergi hesaplama rehberi
- `references/finansal_oranlar.md` - Tüm finansal oran formülleri ve yorumları
- `references/kkeg_rehberi.md` - Kanunen kabul edilmeyen giderler listesi

## Örnekler

### Örnek 1: Mizan Analizi
Kullanıcı: "Bu mizandaki 120 ve 320 hesapları ne anlama geliyor?"
Yanıt: 120 = Alıcılar (Aktif, Ticari Alacak), 320 = Satıcılar (Pasif, Ticari Borç)

### Örnek 2: Vergi Hesaplama
Kullanıcı: "500.000 TL ticari karım var, 50.000 TL KKEG var. Kurumlar vergisi ne olur?"
Hesaplama:
- Mali Kar = 500.000 + 50.000 = 550.000 TL
- Kurumlar Vergisi = 550.000 × 0.25 = 137.500 TL

### Örnek 3: Likidite Analizi
Kullanıcı: "Dönen varlık 1.000.000, stok 300.000, KVYK 400.000. Likidite durumum nasıl?"
Hesaplama:
- Cari Oran = 1.000.000 / 400.000 = 2.5 (İyi)
- Asit-Test = (1.000.000 - 300.000) / 400.000 = 1.75 (Çok İyi)

## Notlar

- Tüm hesaplamalar 2024-2025 Türk vergi mevzuatına göredir
- Enflasyon düzeltmesi 31.12.2024'ten itibaren zorunludur
- Geçici vergi 4. dönem 2022'den itibaren kaldırılmıştır
- Kurumlar vergisi oranı %25'tir (2024)
- Yurt içi asgari kurumlar vergisi 01.01.2025'ten itibaren uygulanacaktır
