---
name: video3d
description: Kubik (blocky) 3D uslubidagi vertikal Reels video yasash - personajlar, yuz ifodalari, aura, portal, janglar, subtitr va ovoz. Foydalanuvchi 3D video yoki serial qismi so'raganda ishlat.
---

# video3d

`engine.html` (three.js) + `render.py`. Faqat `scene.json` yoziladi, dvigatel o'zgartirilmaydi.

## Tartib
1. Ssenariy: 1-kadr 2 soniyada qiziqtirsin. Har kadr 1.5-3 s, bitta qisqa gap.
2. `namuna.json` dan nusxa olib sahna yoz.
3. Sinov: `python3 render.py scene.json x.mp4 --stills /tmp/st` - har kadrni rasm qilib KO'R, tuzat.
4. Ovoz: ElevenLabs'da o'zbekcha matn. MP3 ni yuklab bo'lmasa, foydalanuvchidan so'ra. Kadr `dur` larini ovozga mosla.
5. `python3 render.py scene.json video.mp4 --audio ovoz.mp3`
6. Avval foydalanuvchiga ko'rsat. Ruxsatsiz Instagramga joylama.

Kerak: python playwright, Chrome, ffmpeg, node (three@0.160 o'zi o'rnatiladi).

## scene.json
- `env`: wasteland | city | night | gate (umumiy yoki har kadrda)
- `characters`: id -> shirt, pants, hair, skin, eyes, shoes, coat, trim, spiky, evil
- kadr: `dur`, `sub`, `title`, `flash`, `camera`, `actors`, `fx`
- `camera`: `shot` = wide|medium|close|low|top|over|orbit; `focus`, `from`, `to`, `look`, `fov`, `shake` (0-1)
- actor: `id`, `pos`, `to`, `rot` (gradus, 0 = kameraga), `pose` = idle|walk|run|punch|power|kneel|lie|guard|point|fly, `face` = calm|angry|sad|shock|smile|closed
- fx: `type` = aura|rings|debris|portal|eyes|shadow; `at`, `color`, `delay`

## Sifat qoidalari
- Kadrlar almashsin: uzoq -> yaqin -> past rakurs. Bir xil rakurs ketma-ket kelmasin.
- Har 2-3 kadrda harakat yoki effekt.
- O'z personajlarimiz: boshqa sahifa yoki o'yin qahramonlari, nomi, logosi ko'chirilmaydi.
- Oxirida savol: izoh yozishga chaqir.
