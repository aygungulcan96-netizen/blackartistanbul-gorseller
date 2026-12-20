"""R37–R43 Reels HTML'lerini r36_bilezik.html düzeniyle üretir (yalnızca metin değişir)."""
import os, re
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "reels", "sablon")
T = open(os.path.join(S, "r36_bilezik.html"), encoding="utf-8").read()
HEAD = T.split("<body>")[0]

def html(no, kanca, kelime, boy, tur, alt1, alt2, eski, dil, k1, k2, kutu, baslik3, yol, son):
    y = "".join(
        f'<div class="bold up" style="font-size:{fs}px;line-height:1.35;{"color:var(--terra);" if i == len(yol)-1 else ""}animation:up .5s {13.20+0.9*i:.2f}s both">{t}</div>\n'
        for i, (t, fs) in enumerate(yol))
    return HEAD + f"""<body>
<div class="prog"></div>
<div class="top sansb"><span class="l">SÖZÜN ASLI</span><span class="r">REELS · {no}</span></div>
<div class="scene" style="animation:sceneIn .3s 0.00s both, sceneOut .35s 4.65s forwards">
  <div class="serif up" style="font-size:64px;line-height:1.25;animation:up .6s 0.22s both">{kanca}</div>
  <div class="bold big up" style="font-size:{boy}px;margin-top:110px;animation:pop .7s 0.68s both">{kelime}</div>
  <div class="it up" style="font-size:44px;color:var(--grey);margin-top:20px;animation:up .6s 1.20s both">{tur}</div>
  <div class="serif up" style="font-size:72px;line-height:1.25;margin-top:150px;animation:up .6s 2.25s both">{alt1}<br><span class="it" style="color:var(--terra)">{alt2}</span></div>
</div>
<div class="scene" style="animation:sceneIn .35s 5.18s both, sceneOut .35s 11.60s forwards">
  <div class="up" style="animation:up .6s 5.40s both">
    <div style="display:flex;align-items:baseline;gap:40px;flex-wrap:wrap">
      <span class="it" style="font-size:92px;color:var(--terra)">{eski}</span>
      <span style="font-size:80px;color:var(--gold)">⟶</span>
      <span class="serif" style="font-size:92px">{kelime}</span>
    </div>
    <div class="sans" style="font-size:34px;letter-spacing:.18em;color:var(--grey);margin-top:10px">{dil} ⟶ TÜRKÇE</div>
  </div>
  <div class="serif up" style="font-size:64px;line-height:1.3;margin-top:130px;animation:up .6s 6.90s both">{k1}<br><span class="it" style="color:var(--terra)">{k2}</span></div>
  <div class="sans up" style="font-size:40px;line-height:1.45;margin-top:110px;padding:34px 40px;border-left:8px solid var(--gold);background:rgba(201,162,74,.12);animation:up .6s 8.40s both">{kutu}</div>
</div>
<div class="scene" style="animation:sceneIn .35s 12.08s both, sceneOut .35s 17.40s forwards">
  <div class="serif up" style="font-size:70px;line-height:1.25;animation:up .6s 12.30s both">{baslik3}</div>
  <div style="margin-top:90px">
{y}  </div>
  <div class="it up" style="font-size:52px;color:var(--grey);margin-top:60px;animation:up .5s 15.75s both">{son}</div>
</div>
""" + T[T.index('<div class="scene" style="animation:sceneIn .35s 17.92s both">'):]

R = [
 ("37", "r37_firtina", dict(kanca="Kışın denizi kabartan şey.", kelime="fırtına", boy=250, tur="isim · sert rüzgâr",
   alt1="Adı ise", alt2="talih demekti.", eski="fortuna", dil="LATİNCE",
   k1="Latince anlamı:", k2="talih, kader.", kutu="Denizciler kelimeyi “kötü talih”, yani deniz fırtınası anlamında kullandı.",
   baslik3="Yolculuğu:", yol=[("fortuna (Latince)", 84), ("fortuna (denizci dili)", 76), ("fırtına", 96)],
   son="İngilizce fortune ile aynı kelime.")),
 ("38", "r38_biber", dict(kanca="Acısı da var, tatlısı da.", kelime="biber", boy=300, tur="isim · sebze, baharat",
   alt1="Adı ise", alt2="Hindistan'dan geliyor.", eski="pipéri", dil="YUNANCA",
   k1="Daha gerisi:", k2="Sanskritçe pippalī.", kutu="Önce karabiberin adıydı; sonra Amerika'dan gelen bitkiye de verildi.",
   baslik3="Yolculuğu:", yol=[("pippalī (Sanskritçe)", 80), ("pipéri (Yunanca)", 84), ("biber", 96)],
   son="İngilizce pepper da aynı kökten.")),
 ("39", "r39_tersane", dict(kanca="Gemilerin doğduğu yer.", kelime="tersane", boy=250, tur="isim · gemi yapım yeri",
   alt1="Adı ise", alt2="bir Arapça tamlama.", eski="dār aṣ-ṣināʿa", dil="ARAPÇA",
   k1="Arapça anlamı:", k2="imalat evi, atölye.", kutu="Kelime Türkçeye büyük olasılıkla İtalyanca (Ceneviz) tersanà yoluyla geldi.",
   baslik3="Yolculuğu:", yol=[("dār aṣ-ṣināʿa (Arapça)", 70), ("tersanà (Cenevizce)", 80), ("tersane", 96)],
   son="İngilizce arsenal da aynı tamlamadan.")),
 ("40", "r40_tavla", dict(kanca="Kahvehanelerin zar sesi.", kelime="tavla", boy=300, tur="isim · zar oyunu",
   alt1="Adı ise", alt2="bir tahta parçası.", eski="tabula", dil="LATİNCE",
   k1="Latince anlamı:", k2="tahta, levha.", kutu="Oyunun adı, oynandığı tahtadan geliyor.",
   baslik3="Anlamın yolu:", yol=[("tahta", 96), ("oyun tahtası", 96), ("tavla", 96)],
   son="İngilizce table da aynı kökten.")),
 ("41", "r41_pusula", dict(kanca="Kaybolanın yol göstericisi.", kelime="pusula", boy=290, tur="isim · yön bulma aleti",
   alt1="Adı ise", alt2="küçük bir kutu.", eski="bussola", dil="İTALYANCA",
   k1="İtalyanca anlamı:", k2="küçük kutu.", kutu="Daha gerisi Yunanca pyxís: şimşir ağacından kutu.",
   baslik3="Yolculuğu:", yol=[("pyxís (Yunanca)", 84), ("bussola (İtalyanca)", 84), ("pusula", 96)],
   son="Osmanlıcada adı kıblenümâydı.")),
 ("42", "r42_kurultay", dict(kanca="Büyük toplantıların adı.", kelime="kurultay", boy=220, tur="isim · kurul, meclis",
   alt1="Adı ise", alt2="Moğolcadan.", eski="kurıltay", dil="MOĞOLCA",
   k1="Moğolca anlamı:", k2="toplantı, meclis.", kutu="1206'daki büyük kurultayla yaygınlaştı; eski Türkçede meclise toy denirdi.",
   baslik3="Bugün dilde:", yol=[("Moğolca hural: meclis", 72), ("1932: Türk Dili Kurultayı", 64), ("kurultay", 96)],
   son="Eski bir kelime, yeni toplantılar.")),
 ("43", "r43_hediye", dict(kanca="Yılbaşının vazgeçilmezi.", kelime="hediye", boy=280, tur="isim · armağan",
   alt1="Adı ise", alt2="Arapça.", eski="hadiyya", dil="ARAPÇA",
   k1="Arapça anlamı:", k2="armağan.", kutu="Kaynaklara göre hidayet ile aynı kökten geliyor.",
   baslik3="Aynı kökten:", yol=[("hediye", 96), ("hidayet", 96)],
   son="Bu yıl kime hediye alıyorsunuz?")),
]
for no, ad, kw in R:
    open(os.path.join(S, ad + ".html"), "w", encoding="utf-8").write(html(no, **kw))
    print(ad)
