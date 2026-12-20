import json, os
H = "sozunasli/hafta-2026-12-21/"
G = ["pzt", "sal", "car", "per", "cum", "cmt", "paz"]; T = [f"2026-12-{d:02d}" for d in range(21, 28)]
K = "https://kureansiklopedi.com/tr/detay/"
HT = "#sözünaslı #etimoloji #türkçe #kelimeler"
C = {  # carousel
"pzt": ("kiraz", f"Kirazın adı Yunancadan. 🍒\n\nYunanca \"kerásion\", Eski Yunanca kérasos \"kiraz ağacı\"nın küçültmesi. Giresun'un eski adı Kerasus'un da kirazdan geldiği anlatılır; ama kesin değil.\n\nDünkü sorunun cevabı son karede. Bildiniz mi? 👇\n\n{HT} #kiraz #yunanca #kelimeninhikayesi #bunubiliyormuydun",
        [K + "kiraz-748900", "https://en.wiktionary.com/wiki/%CE%BA%CE%B5%CF%81%CE%AC%CF%83%CE%B9", "https://islamansiklopedisi.org.tr/giresun", "https://www.etymonline.com/word/cherry"]),
"sal": ("robot", f"Robotun kökünde angarya var. 🤖\n\nÇekçe \"robota\": zorunlu iş, angarya. Karel Čapek 1920'de R.U.R. oyununda yapay işçilere bu adı verdi.\n\nDünkü sorunun cevabı son karede. Tahmininiz neydi? 👇\n\n{HT} #robot #çekçe #kelimeninhikayesi #bunubiliyormuydun",
        ["https://www.nisanyansozluk.com/kelime/robot", "https://www.etimolojiturkce.com/kelime/robot/", "https://www.wordorigins.org/big-list-entries/robot"]),
"car": ("ütü", f"Ütü bin yıllık bir Türkçe kelime. 🔥\n\nEski Türkçe üt- \"ateşe tutmak\" fiilinden ütüg; Kaşgarlı'nın sözlüğünde bile geçiyor.\n\nDünkü sorunun cevabı son karede. Bildiniz mi? 👇\n\n{HT} #ütü #öztürkçe #divanülügatittürk #kelimeninhikayesi #bunubiliyormuydun",
        ["https://www.etimolojiturkce.com/kelime/%C3%BCt%C3%BC/", "https://www.wiktionary.com/wiki/%C3%BCt%C3%BC", "https://www.cnnturk.com/yasam/diger/bin-yil-once-turkler-nasil-yasardi-234723"]),
"per": ("ananas", f"Ananas, Güney Amerika'dan geldi. 🍍\n\nTupi-Guarani \"nanas\", Portekizce ananás, Fransızca ananas. İngilizler ise ona çam kozalağı adını verdi: pineapple.\n\nDünkü sorunun cevabı son karede. Pizzada ananas: evet mi, hayır mı? 👇\n\n{HT} #ananas #kelimeninhikayesi #dünyadilleri #bunubiliyormuydun",
        ["https://www.etimolojiturkce.com/kelime/ananas/", "https://www.wiktionary.com/wiki/ananass", "https://www.mentalfloss.com/language/words/why-pineapple-called-pineapple"]),
"cum": ("konfeti", f"Konfeti aslında bir şekerleme. 🎉\n\nİtalyanca \"confetto\": şekerleme, badem şekeri. Karnavalda önce gerçek şekerler atılırdı; kâğıt sonra geldi.\n\nDünkü sorunun cevabı son karede. Yılbaşında konfeti var mı? 👇\n\n{HT} #konfeti #italyanca #yılbaşı #kelimeninhikayesi #bunubiliyormuydun",
        ["https://www.nisanyansozluk.com/kelime/konfeti", "https://www.etimolojiturkce.com/kelime/konfeti/", "https://www.etymonline.com/fr/word/confetti"]),
"cmt": ("hırka", f"Hırkanın adı bir bez parçasından. 🧶\n\nArapça \"ḫirqa\": bez parçası, yama. Dervişlerin yamalı giysisinin adıydı; bugün kışın omzumuzda.\n\nDünkü sorunun cevabı son karede. Hırka mı, kazak mı? 👇\n\n{HT} #hırka #arapça #kelimeninhikayesi #bunubiliyormuydun",
        ["https://islamansiklopedisi.org.tr/hirka", K + "hirka-2", "https://www.etimolojiturkce.com/kelime/h%C4%B1rka/"]),
"paz": ("şampanya", f"Şampanyanın adı bir ovadan. 🥂\n\nFransa'daki Champagne bölgesinin adı, Latince campania \"ova, düzlük\"ten geliyor. Kampanya da aynı ailenin üyesi.\n\nDünkü sorunun cevabı son karede. Yarın yeni hafta 👇\n\n{HT} #şampanya #fransızca #latince #kelimeninhikayesi #bunubiliyormuydun",
        ["https://www.etimolojiturkce.com/kelime/%C5%9Fampanya/", "https://www.wiktionary.com/wiki/champagne", "https://www.wissen.de/wortherkunft/Champagner"]),
}
CTA = "Kökü seni şaşırtan kelimeyi yorumlara yaz!"
R = {  # reels
"pzt": ("37", "fırtına", f"Fırtına aslında \"talih\" demekti. 🌊\nLatince fortuna \"talih\"; denizciler onu deniz fırtınası anlamında kullandı. İtalyanca ya da Rumca yoluyla geldiği düşünülüyor.\n{CTA}\n\n{HT} #fırtına #latince #kelimeninkökeni #bunubiliyormuydun",
        [K + "firtina-750022", "https://kaikki.org/dictionary/Ottoman%20Turkish/meaning/%D9%81/%D9%81%D9%88/%D9%81%D9%88%D8%B1%D8%B7%D9%86%D9%87.html"]),
"sal": ("38", "biber", f"Biber Hindistan'dan yola çıktı. 🌶️\nYunanca pipéri, daha gerisi Sanskritçe pippalī. Önce karabiberin adıydı; İngilizce pepper da aynı kökten.\n{CTA}\n\n{HT} #biber #sanskritçe #kelimeninkökeni #bunubiliyormuydun",
        [K + "biber-5f5fa", "https://www.wiktionary.com/wiki/biber", "https://www.etymonline.com/index.php?term=pepper"]),
"car": ("39", "tersane", f"Tersane bir Arapça tamlama. ⚓\nArapça dār aṣ-ṣināʿa \"imalat evi\"; Türkçeye büyük olasılıkla İtalyanca (Ceneviz) tersanà yoluyla geldi. İngilizce arsenal da aynı kökten.\n{CTA}\n\n{HT} #tersane #arapça #kelimeninkökeni #bunubiliyormuydun",
        ["https://islamansiklopedisi.org.tr/tersane", K + "tersane-750095", "https://www.wiktionary.com/wiki/tersane"]),
"per": ("40", "tavla", f"Tavla bir tahta parçası. 🎲\nKökü Latince tabula \"tahta, levha\": oyunun adı oynandığı tahtadan. İngilizce table da aynı kökten.\n{CTA}\n\n{HT} #tavla #latince #kelimeninkökeni #bunubiliyormuydun",
        [K + "tavla-cf9bd", "https://kaikki.org/dictionary/All%20languages%20combined/meaning/t/ta/tavla.html", "https://en.wiktionary.com/wiki/%CF%84%CE%AC%CE%B2%CE%BB%CE%B9"]),
"cum": ("41", "pusula", f"Pusula \"küçük kutu\" demek. 🧭\nİtalyanca bussola; daha gerisi Yunanca pyxís, şimşir ağacından kutu. Osmanlıcada pusulaya kıblenümâ denirdi.\n{CTA}\n\n{HT} #pusula #italyanca #kelimeninkökeni #bunubiliyormuydun",
        [K + "pusula-2", "https://islamansiklopedisi.org.tr/pusula", "https://kaikki.org/dictionary/Italian/meaning/b/bu/bussola.html"]),
"cmt": ("42", "kurultay", f"Kurultay Moğolcadan geldi. 🏛️\nMoğolca kökü \"toplantı, meclis\" demek; 1206'daki büyük kurultayla yaygınlaştı. Eski Türkçede meclise toy denirdi.\n{CTA}\n\n{HT} #kurultay #moğolca #kelimeninkökeni #bunubiliyormuydun",
        ["https://islamansiklopedisi.org.tr/kurultay", K + "kurultay-2"]),
"paz": ("43", "hediye", f"Hediye Arapça bir kelime. 🎁\nArapça hadiyya \"armağan\"; kaynaklara göre hidayet ile aynı kökten. Bu yıl kime hediye alıyorsunuz?\n{CTA}\n\n{HT} #hediye #arapça #yılbaşı #kelimeninkökeni",
        ["https://en.wiktionary.com/wiki/hediye", K + "hediye-1f385"]),
}
FN = {"fırtına": "firtina"}
O = {"pzt": "robot", "sal": "ütü", "car": "ananas", "per": "konfeti", "cum": "hırka", "cmt": "şampanya", "paz": "nar"}
A = {  # 19:30
"pzt": ("hangisi türkçe", "Üç kelime, yalnızca biri Türkçe. 🔍\n\nKazan, tencere, tava… Üçü de mutfakta. Sizce hangisi aslen Türkçe? Tahmininizi yorumlara yazın; cevap 20:30'da ilk yorumda.\n\n#sözünaslı #etimoloji #türkçe #kelimeoyunu #bilmece #quiz #kelimeler",
        ["https://en.wikipedia.org/wiki/Kazan_(cookware)", "https://kaweah.freedombox.rocks/kiwix/content/wiktionary_en_all_maxi_2023-04/A/kazan", "https://kaikki.org/dictionary/Ottoman%20Turkish/meaning/%D8%AA/%D8%AA%D9%86/%D8%AA%D9%86%D8%AC%D8%B1%D9%87.html", "https://kelimeler.gen.tr/tencere-nedir-ne-demek-299577", "https://www.etimolojiturkce.com/kelime/tava/"]),
"sal": ("göçmen kelimeler", "Türk dillerinden Macarcaya üç kelime. ✈️\n\nMacarca árpa bizim arpa, ökör öküz, tenger de deniz. Eski Ogur Türkçesinden geçtikleri için z yerine r duyuluyor.\n\nSizin bildiğiniz göçmen kelime hangisi? Yorumlara yazın 👇\n\n#sözünaslı #etimoloji #türkçe #göçmenkelimeler #macarca #kelimeler #bunubiliyormuydun",
        ["https://mnytud.arts.unideb.hu/tananyag/gyorffye/torok_jovevenyszavak.pdf", "https://kaikki.org/dictionary/Hungarian/meaning/%C3%A1/%C3%A1r/%C3%A1rpa.html", "https://www.wikiwand.com/en/dictionary/tenger"]),
"car": ("herkes", "Herkez mi, herkes mi? ✍️\n\nDoğrusu \"herkes\". Farsça her \"her\" + kes \"kişi\": yani her kişi. Kelimede z yok.\n\nEn çok karıştırdığınız kelime hangisi? 👇\n\n#sözünaslı #etimoloji #türkçe #yanlışbilinenler #yazımkuralları #kelimeler #bunubiliyormuydun",
        [K + "herkes-sozluk", "https://kaikki.org/dictionary/Turkish/meaning/h/he/herkes.html"]),
"per": ("kazan kaldırmak", "\"Kazan kaldırmak\" ne demek? 🍲\n\nAyaklanmak, isyan etmek. Yeniçerilerin isyan ederken kazanlarını devirdiği anlatılır; bazı tarihçiler bu anlatıya ihtiyatla yaklaşır.\n\nBildiğiniz başka bir yeniçeri deyimi var mı? 👇\n\n#sözünaslı #etimoloji #türkçe #deyimler #deyiminaslı #yeniçeri #kelimeler",
        ["https://hurriyetdailynews.com/opinion/aylin-oney-tan/the-janissary-the-coup-and-the-cauldron-102015", "https://atlasobscura.com/articles/what-did-janissaries-eat", "https://www.karar.com/yazarlar/hakan-erdem/dilimiz-varmiyor-ama-ayaklanmadilar-galiba-717"]),
"cum": ("aynı kökten", "Dört kelime, tek kök: b-d-l. 🔁\n\nBedel, tebdil, mübadele, aptal… Arapça b-d-l kökü \"yerine koymak, değiştirmek\". Aptal, abdal'dan geliyor: bir zamanlar gezgin dervişlerin adıydı.\n\nBu aileye bir kelime daha ekleyebilir misiniz? 👇\n\n#sözünaslı #etimoloji #türkçe #kelimeaileleri #arapça #kelimeler #bunubiliyormuydun",
        ["https://islamansiklopedisi.org.tr/abdal", K + "abdal-2", "https://kaikki.org/dictionary/Turkish/meaning/a/ap/aptal.html"]),
"cmt": ("büyük quiz", "Haftanın büyük quiz'i! 🏆\n\nBu haftanın dört kelimesinden yalnızca biri öz Türkçe. Hangisi? Cevabınızı yorumlara yazın; doğru cevap 20:30'da ilk yorumda.\n\n#sözünaslı #etimoloji #türkçe #quiz #kelimeoyunu #öztürkçe #kelimeler",
        ["https://www.etimolojiturkce.com/kelime/%C3%BCt%C3%BC/", K + "tavla-cf9bd", K + "biber-5f5fa", "https://www.nisanyansozluk.com/kelime/robot"]),
"paz": ("haftanın özeti", "Bir haftada 14 kelime, on dil. 🌍\n\nTupi-Guaraniden Moğolcaya, Çekçeden Sanskritçeye; kirazdan hediyeye, kelimeler uzun yollardan geldi.\n\nBu haftanın en şaşırtıcısı hangisiydi? Yorumlara yazın 👇 Kaydedin, tekrar bakın.\n\n#sözünaslı #etimoloji #türkçe #kelimeler #haftanınözeti #dil #bunubiliyormuydun", []),
}
YORUM = {"pzt": "Cevap: A) kazan. Kaşgarlı'nın sözlüğünde (11. yüzyıl) kazğan olarak geçer; kökünde \"oymak\" anlamındaki kaz- fiili var. Tencere Arapça ṭancara'dan, tava Farsça tāve'den geliyor. ✦",
         "cmt": "Cevap: B) ütü. Eski Türkçe üt- \"ateşe tutmak\" fiilinden; Kaşgarlı'da ütüg. Tavla Latince tabula'ya, biber Yunanca pipéri'ye, robot Çekçe robota'ya dayanıyor. ✦"}
P = []
def rec(t, s, tur, k, dos, **kw):
    r = {"id": f"{t}_{s.replace(':', '')}", "tarih": t, "saat": s, "tur": tur, "kelime": k, "dosyalar": dos}; r.update(kw)
    r.setdefault("kaynaklar", []); r.update(onay=True, paylasildi=False, media_id=None); P.append(r)
for g, t in zip(G, T):
    k, cap, src = C[g]; rec(t, "09:00", "carousel", k, [f"{H}{g}_sabah_{i}.jpg" for i in range(1, 6)], caption=cap, kaynaklar=src)
    no, rk, rc, rs = R[g]
    rec(t, "12:00", "reels", rk, [f"sozunasli/reels/r{no}_{FN.get(rk, rk)}.mp4"], caption=rc, thumb_offset=1500, kaynaklar=rs)
    rec(t, "13:00", "story", O[g], [f"{H}{g}_ogle_hikaye.jpg"])
    ak, ac, asrc = A[g]; rec(t, "19:30", "image", ak, [f"{H}{g}_aksam.jpg"], caption=ac, kaynaklar=asrc)
    if g in YORUM: rec(t, "20:30", "comment", ak, [], hedef_id=f"{t}_1930", mesaj=YORUM[g])
    rec(t, "21:00", "story", k, [f"{H}{g}_aksam_hikaye.jpg"])
json.dump(P, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plan.json"), "w"), ensure_ascii=False, indent=1)
print(len(P))
