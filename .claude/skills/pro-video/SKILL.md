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

## 3. Ovoz va tovushlar (ElevenLabs)
- O'zbek ovozi (sinalgani "Abdulloh - Natural Uzbek"), eleven_v4, 1 variant. So'z vaqtlariga sahna va subtitrni mosla.
- Zarba, qilich, portlash tovushlarini ham ElevenLabs'dan ol.
- Har olishdan oldin `account_get_usage` va `estimate_only` bilan tekshir. Limitga sig'masa OLMA, pullik narsa sotib olma; o'rniga `music.py` tovushlarini ishlat va buni ayt.
- MP3 ni yuklab bo'lmasa, foydalanuvchidan chatga tashlashni so'ra.

## 4. Grafika sifati
- Qatlamlar: fon (yulduz, zarrachalar, uzoq obyektlar), o'rta plan (dekoratsiya), oldingi plan (qahramon).
- Harakat: easing va overshoot, ketma-ket paydo bo'lish, kamera yaqinlashishi, silkinish, sahnalar orasida o'tish. Qotib turgan kadr bo'lmasin.
- Effektlar: zarba halqasi, uchqun, portlash, chaqnash, jon chizig'i, raqamlar.
- Matn: xavfsiz zonada (y 200-1500), o' va g' uchun ‘ belgisi, yorug' obyekt ustida ham o'qiladigan soya.
- Hammasi `window.renderFrame(t)` orqali, tasodif faqat seed bilan.

## 5. Silliq Roblox jang uslubi (Roblox yoki jang so'ralganda ASOSIY uslub)
Boshlang'ich kod: `scripts/roblox_scene.html` (`SCENE=roblox_scene.html python3 render.py test 0.95 2.6 4.5`). Noldan yozma, shuni kengaytir.

Ko'rinish:
- Silliq, lekin YALTIROQ EMAS: roughness 0.6+, clearcoat deyarli yo'q, bloom past (0.3 atrofida). Minecraft emas.
- Sochlar tartibli taralgan: tutamlar bir tekis, tasodifiy tikanak yo'q.
- Odamga o'xshash: bo'yin, quloq, burun, barmoq, tirsak va tizza, ifodali ko'z va qosh, kapyushon, krossovka.
- Original personajlar, Roblox logosisiz.

Jang (videoning asosiy qismi):
- Katta, keng, uchli yorug' qilichlar (oltin dastali), qilich izi.
- Zarba halqalari, nurlar, chaqnash, parchalar, chaqmoq, energiya nurlari, portlash, kamera silkinishi, sekinlashtirilgan lahza, jon chizig'i.
- Ulkan boss yerdan chiqadi, ulkan minoralar qulaydi; kadr juda katta va boy bo'lsin.
- Sahnalar: hook to'qnashuvi, boss chiqishi, ketma-ket zarbalar, birlashgan hujum, portlash va chaqiriq.
- Effektlar chiroyli, lekin qahramon va yuzni oqartirib yubormasin.

## 6. Render va ovoz
- `scripts/scene.html` namuna (1080x1920, 30 fps): sahnalar, `words`, sarlavha va DUR ni almashtir.
- Sinov: `python3 render.py test 1 5 9` va kadrlarni ko'r.
- To'liq: `python3 render.py <boshi> <oxiri> p0.mp4`, qismlarni concat qil.
- `scripts/music.py` vaqtlarini mosla. Ovoz + past musiqa + zarba tovushlari, -14 LUFS. Fayl 30 MB dan kichik.

## 7. Topshirish
- Videoni yubor. Instagram yoki GitHubga faqat foydalanuvchi aytganda joyla.
- Instagram: ochiq GitHub URL yoki yuklash oynasi; AI ovoz bo'lsa `is_ai_generated: true`.
