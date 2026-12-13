"""R30–R36 Reels HTML'lerini r29_noel.html düzeniyle üretir (yalnızca metin değişir)."""
import os, re
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "reels", "sablon")
T = open(os.path.join(S, "r29_noel.html"), encoding="utf-8").read()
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
 ("30", "r30_lahana", dict(kanca="Kışın sofradaki sebze.", kelime="lahana", boy=280, tur="isim · sebze",
   alt1="Adı ise", alt2="bir zamanlar tüm sebzelerin.", eski="lákhanon", dil="YUNANCA",
   k1="Eski Yunanca anlamı:", k2="sebze, yeşillik.", kutu="Bahçede yetişen her türlü sebzenin adıydı; Türkçede tek bir sebzeye kaldı.",
   baslik3="Yolculuğu:", yol=[("lákhanon (Antik Yunanca)", 66), ("láchano (Yunanca)", 80), ("lahana", 96)],
   son="Genel bir ad, tek bir sebze oldu.")),
 ("31", "r31_zencefil", dict(kanca="Kışın çaya katılan kök.", kelime="zencefil", boy=230, tur="isim · baharat bitkisi",
   alt1="Adı ise", alt2="Hindistan'dan yola çıktı.", eski="zanjabil", dil="FARSÇA",
   k1="Daha gerisi:", k2="Sanskritçe śṛṅgavera.", kutu="İngilizce ginger da aynı Hint kökünden, başka bir yoldan geliyor.",
   baslik3="Yolculuğu:", yol=[("śṛṅgavera (Sanskritçe)", 76), ("zanjabil (Farsça)", 80), ("zencefil", 96)],
   son="Osmanlıcada zencebil diye de geçer.")),
 ("32", "r32_takvim", dict(kanca="Duvarda yaprak yaprak eksilir.", kelime="takvim", boy=290, tur="isim · günleri gösteren çizelge",
   alt1="Adı ise", alt2="düzeltmek demek.", eski="taqwīm", dil="ARAPÇA",
   k1="Sözlük anlamı:", k2="doğrultmak, düzeltmek.", kutu="Bir de değer biçmek, düzene koymak: zamanı düzene koyan çizelge.",
   baslik3="Anlamın yolu:", yol=[("doğrultmak", 96), ("düzene koymak", 96), ("takvim", 96)],
   son="Yeni yılın takvimi hazır mı?")),
 ("33", "r33_tarcin", dict(kanca="Sütlacın üstündeki koku.", kelime="tarçın", boy=300, tur="isim · baharat",
   alt1="Adı ise", alt2="bir Çin ağacı.", eski="dārčīn", dil="FARSÇA",
   k1="Farsça anlamı:", k2="Çin ağacı, Çin odunu.", kutu="dār “ağaç, odun” + čīn “Çin”: baharat bir ağaç kabuğu.",
   baslik3="Yolculuğu:", yol=[("dār-e čīnī (Farsça)", 80), ("dārčīn", 90), ("tarçın", 96)],
   son="Osmanlıcada darçın diye de yazılırdı.")),
 ("34", "r34_murekkep", dict(kanca="Kalemin can suyu.", kelime="mürekkep", boy=185, tur="isim · yazı sıvısı",
   alt1="Adı ise", alt2="karışım demek.", eski="murakkab", dil="ARAPÇA",
   k1="Arapça anlamı:", k2="birleştirilmiş, bileşik.", kutu="Birkaç maddenin karışımından yapıldığı için bu adı aldı.",
   baslik3="Anlamın yolu:", yol=[("birleştirmek", 96), ("bileşik", 96), ("mürekkep", 96)],
   son="Eski dilde “bileşik” anlamıyla da kullanılırdı.")),
 ("35", "r35_istakoz", dict(kanca="Denizin zırhlı canlısı.", kelime="ıstakoz", boy=270, tur="isim · deniz kabuklusu",
   alt1="Adı ise", alt2="Bizans'tan kalma.", eski="astakós", dil="YUNANCA",
   k1="Bizans Yunancasından:", k2="astakós.", kutu="Eski Yunancada aynı kelime kulak içindeki bir boşluğun da adıydı.",
   baslik3="Yolculuğu:", yol=[("astakós (Yunanca)", 84), ("ıstakos (Osmanlıca)", 84), ("ıstakoz", 96)],
   son="Latince astacus da aynı kelimeden.")),
 ("36", "r36_bilezik", dict(kanca="Bileğin süsü.", kelime="bilezik", boy=270, tur="isim · takı",
   alt1="Adı ise", alt2="öz Türkçe.", eski="bilezük", dil="ESKİ TÜRKÇE",
   k1="Kökünde:", k2="bilek.", kutu="Bilek ile yüzüğün birleşimi olarak açıklanıyor.",
   baslik3="Eski biçimleri:", yol=[("bilezük", 96), ("bilerzük", 96), ("bilezik", 96)],
   son="Bilekten bileziğe, öz Türkçe bir takı.")),
]
for no, ad, kw in R:
    open(os.path.join(S, ad + ".html"), "w", encoding="utf-8").write(html(no, **kw))
    print(ad)
