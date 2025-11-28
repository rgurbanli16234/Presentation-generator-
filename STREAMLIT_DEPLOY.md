# Təqdimat Generatoru - Streamlit Tətbiqi

Bu tətbiq PDF və ya DOCX fayllarından AI köməyi ilə PowerPoint təqdimatları yaradır.

## Xüsusiyyətlər

- 📄 PDF və DOCX fayl dəstəyi
- 🤖 Google Gemini AI ilə təqdimat generasiyası
- 📊 Qrafik və vizual elementlər
- 💾 PowerPoint formatında yükləmə

## Streamlit Cloud-da Deploy

### 1. GitHub Repozitoriyası Yaradın

1. GitHub-da yeni repozitoriya yaradın
2. Bu proyekti repozitoriyaya yükləyin:

```bash
cd "c:\Users\Rasul\Downloads\Task_D (5)\Task_D (4)\Task_D (3)\Task_D\Task_D"
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/sizin-istifadeci-adiniz/presentation-generator.git
git push -u origin main
```

### 2. Streamlit Cloud-da Deploy Edin

1. [share.streamlit.io](https://share.streamlit.io) saytına daxil olun
2. GitHub hesabınızla giriş edin
3. "New app" düyməsinə basın
4. Repozitoriyanızı seçin:
   - **Repository**: sizin-istifadeci-adiniz/presentation-generator
   - **Branch**: main
   - **Main file path**: main.py
5. "Advanced settings" bölməsinə keçin
6. "Secrets" bölməsinə API key-inizi əlavə edin:

```toml
GOOGLE_API_KEY = "sizin_google_api_key_buraya"
```

7. "Deploy!" düyməsinə basın

### 3. API Key Əldə Etmək

Google Gemini API key əldə etmək üçün:

1. [Google AI Studio](https://makersuite.google.com/app/apikey) saytına daxil olun
2. "Create API Key" düyməsinə basın
3. API key-i kopyalayın və Streamlit Cloud secrets-ə əlavə edin

## Lokal İstifadə

```bash
# Virtual mühit yaradın
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Asılılıqları quraşdırın
pip install -r requirements.txt

# .streamlit/secrets.toml faylı yaradın və API key əlavə edin
# və ya .env faylında GOOGLE_API_KEY təyin edin

# Tətbiqi işə salın
streamlit run main.py
```

## İstifadə

1. PDF və ya DOCX faylını yükləyin
2. Slayd sayını seçin (minimum 5)
3. Vizual elementlərin daxil edilməsini seçin
4. "PPTX Yarat" düyməsinə basın
5. Hazır təqdimatı yükləyin

## Texniki Detallar

- **Framework**: Streamlit
- **AI Model**: Google Gemini
- **Fayl Formatları**: PDF, DOCX
- **Çıxış**: PowerPoint (PPTX)

## Problemlərin Həlli

**API xətası alırsınız?**
- Streamlit Cloud secrets-də GOOGLE_API_KEY-in düzgün təyin olunduğunu yoxlayın
- API key-in aktiv olduğunu və kvotanızın olduğunu yoxlayın

**Fayl oxuna bilmir?**
- PDF-də mətn olduğundan əmin olun (yalnız şəkil olan PDF-lər dəstəklənmir)
- DOCX faylının pozulmadığından əmin olun

## Lisenziya

Bu layihə demo məqsədləri üçün hazırlanmışdır.
