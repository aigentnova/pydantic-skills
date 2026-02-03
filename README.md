# Pydantic Skills

Modüler ve genişletilebilir AI agent beceri sistemi. **Progressive disclosure** pattern ile context window sınırlamalarını aşar.

## Özellikler

- **Progressive Disclosure**: Beceriler talep üzerine yüklenir, context tasarrufu sağlar
- **Framework Agnostic**: Herhangi bir AI framework ile çalışır
- **Type Safe**: Pydantic modelleri ve tam tip desteği
- **Genişletilebilir**: Kolay beceri ekleme yapısı
- **Türkçe Desteği**: Türkçe dil talimatları ve finansal analiz becerileri

## Beceriler (Skills)

| Beceri | Açıklama |
|--------|----------|
| `hava_durumu` | Open-Meteo API ile hava durumu sorgulama |
| `dunya_saati` | WorldTimeAPI ile dünya saatleri |
| `akademik_arama` | Semantic Scholar ile akademik makale arama |
| `kod_analiz` | Kapsamlı kod inceleme ve güvenlik analizi |
| `tarif_asistani` | TheMealDB/Spoonacular ile yemek tarifleri |
| `finansal_analiz` | Türk muhasebe sistemi, mizan ve vergi analizi |

## Hızlı Başlangıç

### Kurulum

```bash
# Repo'yu klonla
git clone https://github.com/aigentnova/pydantic-skills.git
cd pydantic-skills

# Bağımlılıkları yükle
uv sync

# Ortam değişkenlerini ayarla
cp .env.example .env
# .env dosyasını düzenle
```

### Yapılandırma (.env)

```bash
# OpenRouter (Önerilen)
LLM_PROVIDER=openrouter
LLM_API_KEY=sk-or-v1-your-key
LLM_MODEL=anthropic/claude-sonnet-4-5

# Veya Yerel Model (Ollama/llama.cpp)
LLM_PROVIDER=ollama
LLM_API_KEY=not-needed
LLM_MODEL=your-model-name
LLM_BASE_URL=http://localhost:8081/v1
```

### Çalıştırma

```bash
uv run python -m src.cli
```

## Mimari

```
pydantic-skills/
├── src/                    # Kaynak kodlar
│   ├── agent.py            # Ana agent
│   ├── skill_loader.py     # Beceri keşfi
│   ├── skill_tools.py      # Progressive disclosure araçları
│   ├── skill_toolset.py    # Tool tanımları
│   ├── http_tools.py       # HTTP araçları
│   └── cli.py              # CLI arayüzü
│
├── skills/                 # Beceri kütüphanesi
│   ├── hava_durumu/        # Hava durumu
│   ├── dunya_saati/        # Dünya saatleri
│   ├── akademik_arama/     # Akademik arama
│   ├── kod_analiz/         # Kod inceleme
│   ├── tarif_asistani/     # Yemek tarifleri
│   └── finansal_analiz/    # Finansal analiz (Türkiye)
│
└── tests/                  # Testler
```

## Progressive Disclosure Nasıl Çalışır?

```
Seviye 1: Metadata (~100 token/beceri)
    → Sistem prompt'ta kısa açıklama
    → Agent hangi becerinin gerekli olduğuna karar verir

Seviye 2: Tam Talimatlar (talep üzerine)
    → SKILL.md dosyası yüklenir
    → Detaylı kullanım talimatları

Seviye 3: Kaynaklar (talep üzerine)
    → Referans dosyaları, API dokümantasyonu
    → Sadece gerektiğinde yüklenir
```

## Kendi Becerinizi Oluşturun

```bash
# 1. Klasör oluştur
mkdir -p skills/benim_becerim/references

# 2. SKILL.md oluştur
cat > skills/benim_becerim/SKILL.md << 'EOF'
---
name: benim_becerim
description: Beceri açıklaması
version: 1.0.0
author: Nova
---

# Benim Becerim

## Ne Zaman Kullanılır
- Durum 1
- Durum 2

## Talimatlar
...

## Kaynaklar
- `references/rehber.md` - Detaylı rehber
EOF
```

## Testler

```bash
# Tüm testler
uv run pytest tests/ -v

# Belirli test
uv run pytest tests/test_skill_loader.py -v
```

## Lisans

MIT

## Yazar

Nova (aigentnova@gmail.com)
