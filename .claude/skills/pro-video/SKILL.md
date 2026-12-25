---
name: pro-video
description: Foydalanuvchi video, Reels, animatsiya, 3D yoki Roblox uslubidagi video so'raganda ishlat. Murakkab, professional video yasaydi (Three.js, ElevenLabs o'zbek ovozi, subtitr, musiqa, MP4).
---

# Professional 3D video

## 1. Boshlashdan oldin
- Mavzu, uslub va davomiylik aniq bo'lmasa, bitta qisqa savol ber. Uslub yangi bo'lsa, namuna skrinshot so'ra (Instagramdagi boshqa sahifalarni ko'rib bo'lmaydi).
- Instagram ulangan bo'lsa, qaysi videolar ko'proq odamga yetganini ko'r.
- Asboblar: `ffmpeg`, `python3` + playwright, `npm i three@0.170 @fontsource/unbounded @fontsource/montserrat`.

## 2. Ssenariy
- Dastlabki 3 soniyada kuchli hook. Har sahna 2-5 soniya, bitta aniq g'oya, bitta katta markaziy obyekt yoki voqea.
- Oxirida bitta chaqiriq (izoh, obuna).

## 3. Ovoz
- ElevenLabs: o'zbek ovozi (sinalgani "Abdulloh - Natural Uzbek"), eleven_v4, 1 variant. So'z vaqtlarini olib, sahna va subtitrlarni shunga mosla.
- MP3 ni yuklab bo'lmasa, foydalanuvchidan chatga tashlashni so'ra.

## 4. Grafika sifati
- Qatlamlar: fon (yulduz, zarrachalar, uzoq obyektlar), o'rta plan (dekoratsiya), oldingi plan (qahramon).
- Harakat: easing va overshoot, ketma-ket paydo bo'lish, kamera yaqinlashishi, silkinish, sahnalar orasida o'tish. Qotib turgan kadr bo'lmasin.
- Effektlar: zarba halqasi, uchqun, portlash, chaqnash, jon chizig'i, raqamlar.
- Matn: xavfsiz zonada (y 200-1500), o' va g' uchun ‘ belgisi, yorug' obyekt ustida ham o'qiladigan soya.
- Hammasi `window.renderFrame(t)` orqali, tasodif faqat seed bilan.

## 5. Silliq Roblox uslubi (so'ralganda)
- Minecraft emas: piksel tekstura, kubik yer, kvadrat bosh bo'lmasin.
- Yumaloq bosh, yumshoq qirrali tana, tirsak va tizzali qo'l-oyoq, tutamli taralgan soch, ifodali yuz, kapyushon va krossovka.
- Silliq plastik material, yumshoq soya va aks. Original personajlar, Roblox logosisiz.
- Avval bitta personajni yaqindan render qilib tasdiq ol, keyin to'liq video.

## 6. Render va ovoz
- `scripts/scene.html` namuna (1080x1920, 30 fps): sahnalar, `words`, sarlavha va DUR ni almashtir.
- Sinov: `python3 render.py test 1 5 9` va kadrlarni ko'r.
- To'liq: `python3 render.py <boshi> <oxiri> p0.mp4`, qismlarni concat qil.
- `scripts/music.py` vaqtlarini mosla. Ovoz + past musiqa + zarba tovushlari, -14 LUFS. Fayl 30 MB dan kichik.

## 7. Topshirish
- Videoni yubor. Instagram yoki GitHubga faqat foydalanuvchi aytganda joyla.
- Instagram: ochiq GitHub URL yoki yuklash oynasi; AI ovoz bo'lsa `is_ai_generated: true`.
