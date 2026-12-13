import json, os
H = "sozunasli/hafta-2026-12-14/"
G = ["pzt", "sal", "car", "per", "cum", "cmt", "paz"]; T = [f"2026-12-{d:02d}" for d in range(14, 21)]
K = "https://kureansiklopedi.com/tr/detay/"
HT = "#sözünaslı #etimoloji #türkçe #kelimeler"
C = {  # carousel
"pzt": ("tebeşir", f"Tebeşir, Farsçadan sınıfa. ✏️\n\nTürkçeye Farsça \"tabāşīr\"den geçti; kaynaklar kökünü Sanskritçeye kadar götürüyor. Türkçede 1501'den beri kayıtlı.\n\nDünkü sorunun cevabı son karede. Bildiniz mi? 👇\n\n{HT} #tebeşir #farsça #kelimeninhikayesi #bunubiliyormuydun",
        ["https://www.nisanyansozluk.com/kelime/tebe%C5%9Fir", "https://www.etimolojiturkce.com/kelime/tebe%C5%9Fir/"]),
"sal": ("fındık", f"Fındık, \"Pontus yemişi\". 🌰\n\nYunanca \"(káryon) pontikón\", yani Karadeniz kıyısından gelen yemiş. Orta Farsça ve Arapça üzerinden Türkçeye ulaştı.\n\nDünkü sorunun cevabı son karede. Fındık mı, fıstık mı? 👇\n\n{HT} #fındık #yunanca #kelimeninhikayesi #bunubiliyormuydun",
        ["https://www.wiktionary.com/wiki/%CE%A0%CE%BF%CE%BD%CF%84%CE%B9%CE%BA%CF%8C%CE%BD_%CE%BA%CE%AC%CF%81%CF%85%CE%BF%CE%BD", "https://www.wiktionary.com/wiki/%D8%A8%D9%86%D8%AF%D9%82", "https://dergipark.org.tr/tr/download/article-file/462516", "https://www.thenationalnews.com/arts-culture/2026/07/17/learn-arabic-bunduq-hazelnut/"]),
"car": ("kaplumbağa", f"Kaplumbağa: \"kabuklu kurbağa\". 🐢\n\nEski Türkçe kaplu \"kaplı\" + baka \"kurbağa\". Kurbağa da aynı aileden: kuru baka, \"çıplak bağa\".\n\nDünkü sorunun cevabı son karede. Tahmininiz neydi? 👇\n\n{HT} #kaplumbağa #öztürkçe #kelimeninhikayesi #bunubiliyormuydun",
        ["https://islamansiklopedisi.org.tr/baga", K + "baga-2", "https://wiki.neonvagabond.xyz/content/wiktionary_en_all_nopic_2024-05/A/kaplumba%C4%9Fa"]),
"per": ("satranç", f"Satrancın adı bir ordudan. ♟️\n\nSanskritçe \"caturaṅga\", \"dört unsurlu\": filler, atlar, savaş arabaları ve piyadeler. Farsça çatrang, Arapça şatranc yoluyla geldi.\n\nDünkü sorunun cevabı son karede. Satranç mı, tavla mı? 👇\n\n{HT} #satranç #sanskritçe #kelimeninhikayesi #bunubiliyormuydun",
        ["https://islamansiklopedisi.org.tr/satranc", K + "satranc-2", "https://en.wikipedia.org/wiki/Chaturanga"]),
"cum": ("defter", f"Defter aslında bir deri. 📓\n\nYunanca \"diphthéra\", \"işlenmiş deri\": kâğıttan önce yazı malzemesiydi. Kelime İran yoluyla Arapçaya, oradan Türkçeye geçti.\n\nDünkü sorunun cevabı son karede. Çizgili mi, kareli mi? 👇\n\n{HT} #defter #yunanca #kelimeninhikayesi #bunubiliyormuydun",
        [K + "defter-c90be", "https://islamansiklopedisi.org.tr/defter", "https://www.wiktionary.com/wiki/%CE%B4%CE%B9%CF%86%CE%B8%CE%AD%CF%81%CE%B1"]),
"cmt": ("kanarya", f"Kanarya, adını adalardan aldı. 🐤\n\nİspanyolca \"canario\", \"Kanarya Adaları'na ait\". Adaların Latince adı ise \"canis\" (köpek) kelimesine bağlanıyor; ama bu kesin değil.\n\nDünkü sorunun cevabı son karede. Evde kuş besler misiniz? 👇\n\n{HT} #kanarya #ispanyolca #kelimeninhikayesi #bunubiliyormuydun",
        [K + "kanarya-749890", "https://www.etymonline.com/word/Canary", "https://www.todayifoundout.com/?p=20555"]),
"paz": ("dantel", f"Dantelin içinde bir diş saklı. 🧵\n\nFransızca \"dentelle\": dent \"diş\" + küçültme eki, yani \"küçük diş\". Türkçede önce \"dantela\" diye kayıtlı.\n\nDünkü sorunun cevabı son karede. Yarın yeni hafta 👇\n\n{HT} #dantel #fransızca #kelimeninhikayesi #bunubiliyormuydun",
        [K + "dantel-sozluk-5", "https://en.wiktionary.com/wiki/dentelle", "https://maviboncuk.blogspot.com/2018/10/word-origin-kurdele-kordon-dantel-kadife.html?m=1"]),
}
CTA = "Kökü seni şaşırtan kelimeyi yorumlara yaz!"
R = {  # reels
"pzt": ("30", "lahana", f"Lahana bir zamanlar her sebzenin adıydı. 🥬\nEski Yunanca lákhanon \"sebze, yeşillik\"; Türkçede tek bir sebzeye kaldı.\n{CTA}\n\n{HT} #lahana #yunanca #kelimeninkökeni #bunubiliyormuydun",
        [K + "lahana-748594", "https://en.wiktionary.com/wiki/%CE%BB%CE%AC%CF%87%CE%B1%CE%BD%CE%BF", "https://kaikki.org/dictionary/Ancient%20Greek/meaning/%CE%BB/%CE%BB%CE%AC/%CE%BB%CE%AC%CF%87%CE%B1%CE%BD%CE%BF%CE%BD.html"]),
"sal": ("31", "zencefil", f"Zencefil Hindistan'dan yola çıktı. 🫚\nFarsça zanjabil yoluyla geldi; daha gerisi Sanskritçe śṛṅgavera. İngilizce ginger da aynı kökten.\n{CTA}\n\n{HT} #zencefil #sanskritçe #kelimeninkökeni #bunubiliyormuydun",
        ["https://en.wiktionary.com/wiki/zencefil", "https://partigabor.github.io/spice/book/materials/ginger"]),
"car": ("32", "takvim", f"Takvim \"düzeltmek\" demek. 📅\nArapça taqwīm: doğrultmak, düzene koymak, değer biçmek. Zamanı düzene koyan çizelge.\n{CTA}\n\n{HT} #takvim #arapça #kelimeninkökeni #bunubiliyormuydun",
        [K + "takvim-3", "https://islamansiklopedisi.org.tr/takvim", "https://www.wiktionary.com/wiki/takvim"]),
"per": ("33", "tarçın", f"Tarçın: \"Çin ağacı\". 🌿\nFarsça dārčīn; dār \"ağaç, odun\" + čīn \"Çin\". Osmanlıcada darçın diye de yazılırdı.\n{CTA}\n\n{HT} #tarçın #farsça #kelimeninkökeni #bunubiliyormuydun",
        ["https://www.iranicaonline.org/articles/darcini/", "https://kaweah.freedombox.rocks/kiwix/wiktionary_en_all_maxi_2023-04/tar%C3%A7%C4%B1n"]),
"cum": ("34", "mürekkep", f"Mürekkep \"karışım\" demek. 🖋️\nArapça murakkab \"birleştirilmiş, bileşik\": birkaç maddenin karışımından yapıldığı için bu adı aldı.\n{CTA}\n\n{HT} #mürekkep #arapça #kelimeninkökeni #bunubiliyormuydun",
        [K + "murekkep-2", "https://www.wiktionary.com/wiki/m%C3%BCrekkep"]),
"cmt": ("35", "ıstakoz", f"Istakozun adı Bizans'tan kalma. 🦞\nBizans Yunancası astakós; Osmanlıcada ıstakos. Latince astacus da aynı kelimeden.\n{CTA}\n\n{HT} #ıstakoz #yunanca #kelimeninkökeni #bunubiliyormuydun",
        ["https://kaweah.freedombox.rocks/kiwix/wiktionary_en_all_maxi_2023-04/%C4%B1stakoz", "https://kaikki.org/dictionary/Ancient Greek/meaning/ἀ/ἀσ/ἀστακός.html", "https://cld.bbaw.de/lemma/grc/ἀστακός"]),
"paz": ("36", "bilezik", f"Bilezik öz Türkçe. 💫\nEski Türkçe bilezük; kökünde bilek var. Bilek ile yüzüğün birleşimi olarak açıklanıyor.\n{CTA}\n\n{HT} #bilezik #öztürkçe #kelimeninkökeni #bunubiliyormuydun",
        ["https://wiki.neonvagabond.xyz/content/wiktionary_en_all_nopic_2024-05/A/bilezik", K + "bileklik-2"]),
}
FN = {"tarçın": "tarcin", "mürekkep": "murekkep", "ıstakoz": "istakoz"}
O = {"pzt": "fındık", "sal": "kaplumbağa", "car": "satranç", "per": "defter", "cum": "kanarya", "cmt": "dantel", "paz": "kiraz"}
A = {  # 19:30
"pzt": ("hangisi türkçe", "Üç kelime, yalnızca biri Türkçe. 🔍\n\nKibrit, kaymak, sabun… Sizce hangisi aslen Türkçe? Tahmininizi yorumlara yazın; cevap 20:30'da ilk yorumda.\n\n#sözünaslı #etimoloji #türkçe #kelimeoyunu #bilmece #quiz #kelimeler",
        ["https://www.wiktionary.com/wiki/Reconstruction:Proto-Turkic/ka%C5%84ak", "https://en.wikipedia.org/wiki/Kaymak", K + "kibrit-9e584", K + "sabun-a93ac"]),
"sal": ("göçmen kelimeler", "Türk dillerinden Rusçaya üç kelime. ✈️\n\nRusça kirpich \"tuğla\" bizim kerpiç. Bashmak \"ayakkabı\" başmak'tan. Bashka \"kafa\" da baş'tan.\n\nSizin bildiğiniz göçmen kelime hangisi? Yorumlara yazın 👇\n\n#sözünaslı #etimoloji #türkçe #göçmenkelimeler #rusça #kelimeler #bunubiliyormuydun",
        ["https://languagesoftheworld.info/historical-linguistics/turkic-words-in-russian.html", "https://blogs.reed.edu/langlabbies/2025/09/24/turkisms-in-russian/"]),
"car": ("şoför", "Şöför mü, şoför mü? 🚗\n\nDoğrusu \"şoför\". Fransızca chauffeur \"ateşçi\", chauffer \"ısıtmak\" fiilinden. İlk otomobiller buharla çalıştığı için sürücüye bu ad verildi.\n\nEn çok karıştırdığınız kelime hangisi? 👇\n\n#sözünaslı #etimoloji #türkçe #yanlışbilinenler #yazımkuralları #kelimeler #bunubiliyormuydun",
        ["https://www.etymonline.com/word/chauffeur", "https://www.merriam-webster.com/dictionary/chauffeur"]),
"per": ("dut yemiş bülbül", "\"Dut yemiş bülbüle dönmek\" ne demek? 🐦\n\nSusup kalmak, diyecek söz bulamamak. Kökeni kesin değil; halk arasında bülbülün dut yiyince ötemediği anlatılır.\n\nBu deyimi en son kime söylediniz? 👇\n\n#sözünaslı #etimoloji #türkçe #deyimler #deyiminaslı #kelimeler #türkdili",
        ["https://kureansiklopedi.com/tr/cocuk-detay/dut-yemis-bulbule-donmek-3da53", "https://www.haberturk.com/bu-deyimler-nereden-geliyor-bilgi-seviyenizi-artiracak-hap-bilgiler-3544297"]),
"cum": ("aynı kökten", "Dört kelime, tek kök: d-r-s. 📚\n\nDers, medrese, müderris, tedris… Arapça d-r-s kökü \"okumak, öğrenmek\" demek. Medrese \"ders yeri\", müderris \"ders veren\".\n\nBu aileye bir kelime daha ekleyebilir misiniz? 👇\n\n#sözünaslı #etimoloji #türkçe #kelimeaileleri #arapça #kelimeler #bunubiliyormuydun",
        [K + "muderris-2", "https://www.etymonline.com/word/madrasah", "https://en.wikipedia.org/wiki/Madrasa"]),
"cmt": ("büyük quiz", "Haftanın büyük quiz'i! 🏆\n\nBu haftanın dört kelimesinden yalnızca biri öz Türkçe. Hangisi? Cevabınızı yorumlara yazın; doğru cevap 20:30'da ilk yorumda.\n\n#sözünaslı #etimoloji #türkçe #quiz #kelimeoyunu #öztürkçe #kelimeler",
        ["https://islamansiklopedisi.org.tr/baga", K + "lahana-748594", "https://www.iranicaonline.org/articles/darcini/", "https://kaweah.freedombox.rocks/kiwix/wiktionary_en_all_maxi_2023-04/%C4%B1stakoz"]),
"paz": ("haftanın özeti", "Bir haftada 14 kelime, yedi dil. 🌍\n\nSanskritçeden İspanyolcaya, Yunancadan Fransızcaya; tebeşirden bileziğe, kelimeler uzun yollardan geldi.\n\nBu haftanın en şaşırtıcısı hangisiydi? Yorumlara yazın 👇 Kaydedin, tekrar bakın.\n\n#sözünaslı #etimoloji #türkçe #kelimeler #haftanınözeti #dil #bunubiliyormuydun", []),
}
YORUM = {"pzt": "Cevap: B) kaymak. 11. yüzyıldan beri kayıtlı bir Türkçe kelime. Kibrit Arapça kibrīt \"kükürt\"ten, sabun ise Arapça ṣābūn'dan (o da Latince sāpō'dan) geliyor. ✦",
         "cmt": "Cevap: B) kaplumbağa. Eski Türkçe kaplu \"kaplı\" + baka \"kurbağa\". Lahana Yunancadan, tarçın Farsçadan, ıstakoz Yunancadan geliyor. ✦"}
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
