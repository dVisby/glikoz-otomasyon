# Kurallar

## İçerik (sağlık)
- Her sayı kaynaklı; kaynak ekranda (`source`) ve açıklamada (`sources`) yer alır.
- Öneri türünü doğru aktar: "ideal hedef", "üst sınır", "bir çalışmada" ayrımı korunur. Tek/küçük çalışma genelleme gibi sunulmaz.
- Teşhis, ilaç dozu, tedavi değişikliği önerilmez. Kişiye özel tavsiye yok.
- Kapanış sahnesi her bölümde "Bilgilendirme amaçlıdır · tıbbi tavsiye değildir" notunu taşır.
- Temsili grafikler "TEMSİLİ" etiketi taşır; gerçek ölçüm gibi sunulmaz.
- Marka/ürün adı yalnızca kaynak olarak geçer, reklam dili yok.

## Biçim
- 1080×1920, 30 fps, H.264 + AAC; konuşma 40–55 sn, logo kartı dahil toplam ≤ 62 sn.
- İçerik güvenli alanı: y 250–1450; sağ kenarda Instagram butonları için boşluk.
- Her video logo + çağrı kartıyla biter (otomatik). `cta` metinleri konuya özel yazılır.
- Ses: AURA VOX (ElevenLabs, eleven_v4), voice_offset 0,4 sn.
- Teslimden önce contact sheet ve kapak gözle kontrol edilir.

## Özen (gerçek kişi) kuralı
- Özen'in görüntüsü (LoRA `ozen_v1`, klipler) ve klon sesi ("Kuju") yalnızca Muharrem o istekte açıkça Özen'i istediğinde kullanılır. İstenmediğinde kullanılmaz, önerilmez; önceki bölümde kullanılmış olması izin sayılmaz.
- Kullanıldığında videoda "AI ile oluşturuldu" etiketi ve açıklamada görüntü/ses yapay zekâ notu zorunludur.

## Instagram SEO anahtar kelimeleri (2026-11-28, Muharrem)
- Hesap üç eksende keşfedilir: (1) sağlık ve wellness, (2) kan şekeri ve metabolik sağlık, (3) longevity ve sağlıklı yaşlanma; ek olarak (4) beslenme ve fonksiyonel sağlık, (5) enerji/zindelik/günlük yaşam.
- Açıklamanın **ilk iki cümlesinde** konuya uyan 2–3 doğal anahtar ifade geçsin (ör. "ikigai nedir", "yaşam amacı", "sağlıklı yaşlanma", "kan şekeri dengesi", "yemek sonrası kan şekeri", "besinlerin kan şekerine etkisi"). Mümkünse ilk cümle insanların aradığı soru olsun ("Kan şekerimi nasıl dengelerim?", "Yemekten sonra neden uykum geliyor?"); ekran içi metin/hook da aynı soruyu taşıyabilir.
- Hashtag **3–5 adet**, eksenlerden seçilir; `#glikozgünlüğüm` her zaman var.
- Videonun/gönderinin işlemediği konunun kelimesi kullanılmaz (ör. ikigai videosunda "insülin direnci" yok). Soru başlıkları ("İnsülin direncinden nasıl korunulur?" gibi) ancak içerik gerçekten cevaplıyorsa; iddia kaynağın söylediği ölçüde ("ilişkili bulundu").
- Kaynak künyesi videoya/ekran altına değil **açıklamaya** yazılır (Reels arayüzü alt bölgeyi kapatır); videoda kaynak satırı kullanma.
- Reels'te görsel çeşitliliği: her sahnede farklı görsel + `"kenBurns": true`; başlık hapı yüz/göz hizasının üstünde (`pillY` ≈ 290, `badgeY` ≈ 560); kapanış kısa: `endGap` .2, `endDur` 2.8, `endFast` 2.5; ilk sahne 0. kareden net başlar.
