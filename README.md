# FIZIKA AI — V31

Mobil va kompyuter uchun FastAPI platformasi, 7–11-sinflar.

## Render orqali joylashtirish

Ushbu ZIP ichidagi `fizika_ai_platform` papkasining **ichidagi fayllarni** GitHub repository ildiziga yuklang. Shunda Render sozlamalari:

- **Root Directory:** bo‘sh qoldiring
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Environment Variables

Render → Environment bo‘limida quyidagilarni kiriting:

- `SECRET_KEY` — uzun, tasodifiy maxfiy qiymat
- `TEACHER_SETUP_TOKEN` — alohida uzun maxfiy token
- `COOKIE_SECURE` — `1`
- `OPENAI_API_KEY` — AI funksiyalaridan foydalanilsa, maxfiy API kalit

API kalitlarini GitHub kodiga yoki ochiq xabarga joylamang.

## Birinchi o‘qituvchi akkaunti

1. Render servis ishga tushgach, saytni oching.
2. “O‘qituvchi yaratish” bo‘limiga kiring.
3. Render'da o‘rnatilgan `TEACHER_SETUP_TOKEN` ni kiriting.
4. O‘qituvchi F.I.Sh., login va kuchli parol yarating.
5. Keyin shu login orqali kiring.

## V31 tarkibi

- 7–11-sinflar uchun foydalanuvchi va dars modullari.
- Sinflar yaratish va o‘quvchilarni biriktirish.
- Elektron jurnal: kundalik, BSB, ChSB, uy vazifasi va amaliy ish yozuvlari.
- Masalalar banki va yechimlarni yuborish/baholash.
- AI yordamidagi yechim tahlili va individual o‘qitish (API kaliti talab qilinadi).
- Virtual laboratoriyalar.
- Testlar va bilim xaritasi.
- BSB/ChSB namuna fayllarini yuklash.

## Muhim: hozirgi V31 cheklovlari

- BSB/ChSB namuna fayllarini yuklash ishlaydi, ammo yuklangan PDF/Word asosida 2 ta BSB va 10 ta ChSB variantini avtomatik yaratish funksiyasi ushbu V31 kodida hali yakunlanmagan.
- 60 daqiqalik to‘liq nazorat imtihoni oqimi ham yakunlanmagan.
- Elektron jurnalda ballar saqlanadi; choraklik umumiy natija uchun rasmiy maksimal ball/ulushlar bo‘yicha yakuniy hisoblash qoidasi alohida sozlanishi kerak.
- Dastlabki dars kontenti har bir sinf uchun namuna darajasida. To‘liq yillik reja va 27 mavzuli 7-sinf I chorak rejasini tasdiqlangan ish reja fayli bilan to‘liq bog‘lash lozim.
- AI funksiyalari `OPENAI_API_KEY` bo‘lmasa ishlamaydi; AI bahosini o‘qituvchi tasdiqlashi kerak.

## Ma’lumotlarni saqlash

Render'ning vaqtinchalik diskida SQLite bazasi va yuborilgan fayllar qayta ishga tushirish yoki deploy paytida yo‘qolishi mumkin. O‘quvchilar real ishlatishidan oldin PostgreSQL va doimiy fayl saqlash joyini sozlang.
