"""R44–R50 Reels HTML'lerini r43_hediye.html düzeniyle üretir (yalnızca metin değişir)."""
import os, re
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "reels", "sablon")
T = open(os.path.join(S, "r43_hediye.html"), encoding="utf-8").read()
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
 ("44", "r44_serbet", dict(kanca="Bir yudumluk tatlılık.", kelime="şerbet", boy=270, tur="isim · tatlı içecek",
   alt1="Adı ise", alt2="“bir içim” demek.", eski="šarba", dil="ARAPÇA",
   k1="Arapça anlamı:", k2="bir içim, içecek.", kutu="Kökü Arapça ş-r-b, “içmek”. Bir defada içilen miktarın adıydı.",
   baslik3="Türkçede:", yol=[("šarba (Arapça)", 84), ("şerbet", 96)],
   son="1330'dan beri kayıtlı.")),
 ("45", "r45_simit", dict(kanca="Sabahın susamlı halkası.", kelime="simit", boy=300, tur="isim · susamlı halka",
   alt1="Adı ise", alt2="undan geliyor.", eski="samīd", dil="ARAPÇA",
   k1="Arapça anlamı:", k2="ince un, irmik.", kutu="Arapçaya da daha eski Aramice ve Akkadcadan geçtiği belirtiliyor.",
   baslik3="Anlamın yolu:", yol=[("ince un", 96), ("halka ekmek", 90), ("can simidi", 90)],
   son="Denizdeki simit de adını ondan alıyor.")),
 ("46", "r46_kahkaha", dict(kanca="Gülmenin en yüksek sesi.", kelime="kahkaha", boy=240, tur="isim · yüksek sesli gülüş",
   alt1="Adı ise", alt2="sesin ta kendisi.", eski="qahqaha", dil="ARAPÇA",
   k1="Eski Arap sözlükçülerine göre:", k2="“kah kah” diye gülmek.", kutu="Kelime gülüşün sesini taklit eder: önce kah, sonra bir kah daha.",
   baslik3="Sesin yolu:", yol=[("kah", 96), ("kah kah", 96), ("kahkaha", 96)],
   son="Yani kelime gülerek doğmuş.")),
 ("47", "r47_bergamot", dict(kanca="Çaydaki o tanıdık koku.", kelime="bergamot", boy=210, tur="isim · turunçgil",
   alt1="Adı ise", alt2="Türkçeden gidip döndü.", eski="beğ armudu", dil="TÜRKÇE ⟶ FRANSIZCA",
   k1="Anlamı:", k2="“bey armudu”.", kutu="Önce bir armut türünün adıydı; İtalyanca bergamotta, Fransızca bergamote oldu.",
   baslik3="Yolculuğu:", yol=[("beğ armudu", 88), ("bergamotta", 88), ("bergamot", 96)],
   son="Türkçeye Fransızca üzerinden geri geldi.")),
 ("48", "r48_bere", dict(kanca="Kışın başımızdaki yumuşak şapka.", kelime="bere", boy=300, tur="isim · başlık",
   alt1="Adı ise", alt2="bir pelerinden.", eski="béret", dil="FRANSIZCA",
   k1="Daha gerisi:", k2="Gaskonca berret, “başlık”.", kutu="En eski kökü Geç Latince birrus: kısa, kapüşonlu bir pelerin.",
   baslik3="Yolculuğu:", yol=[("birrus (Latince)", 84), ("berret (Gaskonca)", 84), ("bere", 96)],
   son="Pelerinden başlığa uzun bir yol.")),
 ("49", "r49_dumen", dict(kanca="Gemiyi yöneten kol.", kelime="dümen", boy=280, tur="isim · gemi yönlendirme aracı",
   alt1="Adı ise", alt2="Venedik'ten.", eski="timon", dil="VENEDİKÇE",
   k1="Venedikçe anlamı:", k2="dümen.", kutu="Türkçeye Rumca timóni yoluyla geçti; t'nin d olması da büyük olasılıkla Rumcadan.",
   baslik3="Yolculuğu:", yol=[("timon (Venedikçe)", 84), ("timóni (Rumca)", 84), ("dümen", 96)],
   son="Kökü Latince temo: “sırık, ok”.")),
 ("50", "r50_lamba", dict(kanca="Karanlığın ilacı.", kelime="lamba", boy=300, tur="isim · aydınlatma aracı",
   alt1="Adı ise", alt2="bir meşaleden.", eski="lampás", dil="ESKİ YUNANCA",
   k1="Eski Yunanca anlamı:", k2="meşale.", kutu="Kökü lámpō: “parlamak, ışıldamak”.",
   baslik3="Aynı kökten:", yol=[("lamba", 96), ("lamp (İngilizce)", 84), ("lampe (Fransızca)", 84)],
   son="Işığın adı hep aynı kökten.")),
]
for no, ad, kw in R:
    h = html(no, **kw)
    if ad == "r47_bergamot": h = h.replace("font-size:92px", "font-size:70px")
    open(os.path.join(S, ad + ".html"), "w", encoding="utf-8").write(h)
    print(ad)
