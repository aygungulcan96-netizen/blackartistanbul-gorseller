import json, os
H = "sozunasli/hafta-2026-12-28/"
G = ["pzt", "sal", "car", "per", "cum", "cmt", "paz"]
T = ["2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01", "2027-01-02", "2027-01-03"]
K = "https://kureansiklopedi.com/tr/detay/"
N = "https://www.nisanyansozluk.com/kelime/"
E = "https://www.etimolojiturkce.com/kelime/"
HT = "#sözünaslı #etimoloji #türkçe #kelimeler"
C = {
"pzt": ("nar", f"Narın adı Farsçadan. ❤️\n\nFarsça \"nār\" ya da \"anār\". Yılbaşında kapı önünde nar kırmak bugün yaygın; ama yeni sayılabilecek bir gelenek.\n\nDünkü sorunun cevabı son karede. Bildiniz mi? 👇\n\n{HT} #nar #farsça #yılbaşı #kelimeninhikayesi #bunubiliyormuydun",
        [K + "nar-748913", "https://kaikki.org/dictionary/Turkish/meaning/n/na/nar.html", "https://yemek.com/yeni-yila-girerken-nar-kirmak/"]),
"sal": ("mendil", f"Mendilin yolculuğu Roma'dan başlıyor. 🤧\n\nArapça \"mindīl\": peçete, peşkir. Daha gerisi Latince mantele, \"el bezi\". Türkçede 1341'den beri kayıtlı.\n\nDünkü sorunun cevabı son karede. Kumaş mendil mi, kâğıt mendil mi? 👇\n\n{HT} #mendil #arapça #latince #kelimeninhikayesi #bunubiliyormuydun",
        [N + "mendil", E + "mendil/", "https://kaikki.org/dictionary/Ottoman%20Turkish/meaning/%D9%85/%D9%85%D9%86/%D9%85%D9%86%D8%AF%DB%8C%D9%84.html"]),
"car": ("kilit", f"Kilit aslında \"anahtar\" demekti. 🔑\n\nFarsça \"kilīd\": anahtar. Farsçaya Eski Yunanca kleís \"anahtar\"tan geçtiği düşünülüyor.\n\nDünkü sorunun cevabı son karede. Bildiniz mi? 👇\n\n{HT} #kilit #farsça #yunanca #kelimeninhikayesi #bunubiliyormuydun",
        [E + "kilit/", N + "kitle-", "https://kaikki.org/dictionary/Ottoman%20Turkish/meaning/%D9%83/%D9%83%D9%84/%D9%83%D9%84%DB%8C%D8%AF.html", K + "kilit-748694"]),
"per": ("kut", f"Kutlamanın kökünde bir \"kut\" var. ✨\n\nEski Türkçe \"kut\": baht, tanrısal lütuf, mutluluk. Orhun Yazıtları'nda da Kaşgarlı'nın sözlüğünde de geçiyor.\n\nDünkü sorunun cevabı son karede. Yeni yılınız kutlu olsun! 👇\n\n{HT} #kut #öztürkçe #yeniyıl #kelimeninhikayesi #bunubiliyormuydun",
        [N + "kut", E + "kut/", K + "kutlu-751758", K + "kut-750017"]),
"cum": ("makarna", f"Makarnanın adı güney İtalya'dan. 🍝\n\nİtalyanca \"maccheroni\", Sicilyaca maccarruna. Türkçeye Rumca makarónia yoluyla geçtiği belirtiliyor; İtalyanca kelimenin kökü ise hâlâ belirsiz.\n\nDünkü sorunun cevabı son karede. Makarnayı en çok nasıl seversiniz? 👇\n\n{HT} #makarna #italyanca #kelimeninhikayesi #bunubiliyormuydun",
        [K + "makarna-5c832", E + "makarna/"]),
"cmt": ("çarşaf", f"Çarşaf bir \"gece örtüsü\". 🌙\n\nFarsça \"çâder-şeb\": çâder \"örtü\" + şeb \"gece\". Önce yatak örtüsüydü; sonra bir dış giysinin de adı oldu.\n\nDünkü sorunun cevabı son karede. Bildiniz mi? 👇\n\n{HT} #çarşaf #farsça #kelimeninhikayesi #bunubiliyormuydun",
        [K + "carsaf", "https://www.wiktionary.com/wiki/%DA%86%D8%A7%D8%AF%D8%B1_%D8%B4%D8%A8", "https://en.wikipedia.org/wiki/%C3%87ar%C5%9Faf"]),
"paz": ("patlıcan", f"Patlıcanın adı Hindistan'dan yola çıktı. 🍆\n\nFarsça bādingān, Arapça bādincān; daha gerisi Sanskritçe. Türkçede ilk kayıt Codex Cumanicus, 1303.\n\nDünkü sorunun cevabı son karede. Yarın yeni hafta 👇\n\n{HT} #patlıcan #farsça #sanskritçe #kelimeninhikayesi #bunubiliyormuydun",
        [N + "patl%C4%B1can", K + "patlican-748620", E + "patl%C4%B1can/"]),
}
CTA = "Kökü seni şaşırtan kelimeyi yorumlara yaz!"
R = {
"pzt": ("44", "şerbet", "serbet", f"Şerbet \"bir içim\" demek. 🍹\nArapça šarba: bir defada içilen miktar; kökü ş-r-b \"içmek\". Türkçede 1330'dan beri kayıtlı.\n{CTA}\n\n{HT} #şerbet #arapça #kelimeninkökeni #bunubiliyormuydun",
        [N + "%C5%9Ferbet", E + "%C5%9Ferbet/"]),
"sal": ("45", "simit", "simit", f"Simidin adı undan geliyor. 🥯\nArapça samīd \"ince un, irmik\"; daha gerisi Aramice ve Akkadca. Can simidi de adını ondan alıyor.\n{CTA}\n\n{HT} #simit #arapça #kelimeninkökeni #bunubiliyormuydun",
        [K + "simit-c3103", "https://en.wikipedia.org/wiki/Simit", "https://kaikki.org/dictionary/All%20languages%20combined/meaning/s/si/simit.html"]),
"car": ("46", "kahkaha", "kahkaha", f"Kahkaha gülerek doğmuş bir kelime. 😂\nArapça qahqaha; eski Arap sözlükçüleri onu \"kah kah\" diye gülmenin adı sayar.\n{CTA}\n\n{HT} #kahkaha #arapça #kelimeninkökeni #bunubiliyormuydun",
        ["https://kaikki.org/dictionary/Ottoman%20Turkish/meaning/%D9%82/%D9%82%D9%87/%D9%82%D9%87%D9%82%D9%87%D9%87.html", "https://arabiclexicon.hawramani.com/%d9%82%d9%87%d9%82%d9%87/", E + "kahkaha/"]),
"per": ("47", "bergamot", "bergamot", f"Bergamot Türkçeden gidip geri döndü. 🍋\n\"Beğ armudu\", yani bey armudu; İtalyanca bergamotta, Fransızca bergamote oldu ve Türkçeye geri geldi.\n{CTA}\n\n{HT} #bergamot #türkçedendünyaya #kelimeninkökeni #bunubiliyormuydun",
        [N + "bergamot", "https://www.merriam-webster.com/dictionary/bergamot", "https://kaikki.org/dictionary/English/meaning/b/be/bergamot.html"]),
"cum": ("48", "bere", "bere", f"Bere bir pelerinden geliyor. 🧢\nFransızca béret, Gaskonca berret \"başlık\"; en eski kökü Geç Latince birrus, kapüşonlu kısa pelerin.\n{CTA}\n\n{HT} #bere #fransızca #kelimeninkökeni #bunubiliyormuydun",
        ["https://en.wiktionary.org/wiki/beret", "https://kaikki.org/dictionary/All%20languages%20combined/meaning/b/b%C3%A9/b%C3%A9ret.html", "https://etymologist.ai/word/beret/article"]),
"cmt": ("49", "dümen", "dumen", f"Dümen Venedik'ten geldi. ⛵\nVenedikçe timon \"dümen\"; Türkçeye Rumca timóni yoluyla geçti. Kökü Latince temo, \"sırık\".\n{CTA}\n\n{HT} #dümen #denizcilik #kelimeninkökeni #bunubiliyormuydun",
        ["https://kaikki.org/dictionary/All%20languages%20combined/meaning/%D8%AF/%D8%AF%D9%88/%D8%AF%D9%88%D9%85%D9%86.html", "https://kaikki.org/dictionary/Venetian/meaning/t/ti/tim%C3%B3n.html", "https://learnfeliz.com/node/tr-ZMO8bWVu-dumen"]),
"paz": ("50", "lamba", "lamba", f"Lambanın atası bir meşale. 💡\nEski Yunanca lampás \"meşale\", lámpō \"parlamak\". İngilizce lamp, Fransızca lampe da aynı kökten.\n{CTA}\n\n{HT} #lamba #yunanca #kelimeninkökeni #bunubiliyormuydun",
        [K + "lamba-2ce20", "https://www.etymonline.com/word/lamp"]),
}
O = {"pzt": "mendil", "sal": "kilit", "car": "kut", "per": "makarna", "cum": "çarşaf", "cmt": "patlıcan", "paz": "perde"}
A = {
"pzt": ("hangisi türkçe", "Üç kelime, yalnızca biri Türkçe. 🔍\n\nŞerbet, ayran, tava… Üçü de sofrada. Sizce hangisi aslen Türkçe? Tahmininizi yorumlara yazın; cevap 20:30'da ilk yorumda.\n\n#sözünaslı #etimoloji #türkçe #kelimeoyunu #bilmece #quiz #kelimeler",
        [N + "ayran", K + "ayran-749819", N + "%C5%9Ferbet", E + "tava/"]),
"sal": ("göçmen kelimeler", "Rusçada kalem: \"karandaş\". ✏️\n\nKökü Türk dillerindeki kara taş. Tatarcada kara taş \"grafit\" demek; kelime Rusçada 16.–17. yüzyıldan beri kayıtlı.\n\nSizin bildiğiniz göçmen kelime hangisi? Yorumlara yazın 👇\n\n#sözünaslı #etimoloji #türkçe #göçmenkelimeler #rusça #kelimeler #bunubiliyormuydun",
        ["https://ru.wiktionary.org/wiki/%D0%BA%D0%B0%D1%80%D0%B0%D0%BD%D0%B4%D0%B0%D1%88", "https://kaikki.org/dictionary/Russian/meaning/%D0%BA/%D0%BA%D0%B0/%D0%BA%D0%B0%D1%80%D0%B0%D0%BD%D0%B4%D0%B0%D1%88.html"]),
"car": ("sizin oralarda nasıl denir", "Çekirdek mi, çiğdem mi? 🌻\n\nAyçiçeği çekirdeğinin adı yöreden yöreye değişiyor. Sizin oralarda ne denir? Memleketinle birlikte yorumlara yaz, cevapları pazartesi hikâyede adınla paylaşıyoruz.\n\n#sözünaslı #etimoloji #türkçe #yöreselkelimeler #sizinoralarda #ağızlar #kelimeler", []),
"per": ("pabucu dama atılmak", "\"Pabucu dama atılmak\" ne demek? 👞\n\nGözden düşmek, ikinci plana itilmek. Esnaf teşkilatında kötü iş çıkaranın ayakkabısının dama atıldığı anlatılır; ayrıntılar kaynağa göre değişiyor.\n\nBildiğiniz başka bir esnaf deyimi var mı? 👇\n\n#sözünaslı #etimoloji #türkçe #deyimler #deyiminaslı #ahilik #kelimeler",
        ["https://turkoloji.cu.edu.tr/mine_mengi_sempozyum/tayyibe_uc_deyimler_eski_ogeler.pdf", "https://www.dunya.com/kose-yazisi/dama-attirilmayan-pabuctan-taklit-ayakkabiya/756406", "https://www.gazetevatan.com/gundem/pabucu-dama-atilmak-deyiminin-anlami-buradan-geliyor-2408302"]),
"cum": ("aynı kökten", "Dört kelime, tek kök: ş-r-b. 🔁\n\nŞerbet, şarap, şurup, meşrubat… Arapça ş-r-b kökü \"içmek\"; hepsi içilen bir şeyin adı.\n\nBu aileye bir kelime daha ekleyebilir misiniz? 👇\n\n#sözünaslı #etimoloji #türkçe #kelimeaileleri #arapça #kelimeler #bunubiliyormuydun",
        [N + "%C5%9Farap", N + "%C5%9Ferbet", K + "surup-76561", K + "sarap-97f55"]),
"cmt": ("büyük quiz", "Haftanın büyük quiz'i! 🏆\n\nBu haftanın Reels kelimelerinden biri Türkçeden yola çıkıp dünyayı dolaştı. Hangisi? Cevabınızı yorumlara yazın; doğru cevap 20:30'da ilk yorumda.\n\n#sözünaslı #etimoloji #türkçe #quiz #kelimeoyunu #türkçedendünyaya #kelimeler",
        [N + "bergamot", "https://www.merriam-webster.com/dictionary/bergamot", "https://en.wiktionary.org/wiki/beret", "https://kaikki.org/dictionary/Venetian/meaning/t/ti/tim%C3%B3n.html"]),
"paz": ("haftanın özeti", "Bir haftada 14 kelime, yedi dil. 🌍\n\nSanskritçeden Venedikçeye, Eski Türkçeden Fransızcaya; nardan lambaya, kelimeler uzun yollardan geldi.\n\nBu haftanın en şaşırtıcısı hangisiydi? Yorumlara yazın 👇 Kaydedin, tekrar bakın.\n\n#sözünaslı #etimoloji #türkçe #kelimeler #haftanınözeti #dil #bunubiliyormuydun", []),
}
YORUM = {"pzt": "Cevap: B) ayran. Kaşgarlı'nın sözlüğünde (1073) geçen, Oğuz ve Kıpçak Türkçesine ait eski bir kelime. Şerbet Arapça şarba'dan, tava Farsça tāve'den geliyor. ✦",
         "cmt": "Cevap: C) bergamot. \"Beğ armudu\" İtalyancada bergamotta, Fransızcada bergamote oldu; Türkçeye geri döndü. Bere Fransızcadan, dümen Venedikçeden, kahkaha Arapçadan. ✦"}
P = []
def rec(t, s, tur, k, dos, id_ek="", **kw):
    r = {"id": f"{t}_{s.replace(':', '')}{id_ek}", "tarih": t, "saat": s, "tur": tur, "kelime": k, "dosyalar": dos}; r.update(kw)
    r.setdefault("kaynaklar", []); r.update(onay=True, paylasildi=False, media_id=None); P.append(r)
for g, t in zip(G, T):
    k, cap, src = C[g]; rec(t, "09:00", "carousel", k, [f"{H}{g}_sabah_{i}.jpg" for i in range(1, 6)], caption=cap, kaynaklar=src)
    no, rk, fn, rc, rs = R[g]
    rec(t, "12:00", "reels", rk, [f"sozunasli/reels/r{no}_{fn}.mp4"], caption=rc, thumb_offset=1500, kaynaklar=rs)
    rec(t, "13:00", "story", O[g], [f"{H}{g}_ogle_hikaye.jpg"])
    if g == "car": rec(t, "13:00", "story", "sizin oralarda nasıl denir", [f"{H}car_ogle_hikaye_2.jpg"], id_ek="b")
    ak, ac, asrc = A[g]; rec(t, "19:30", "image", ak, [f"{H}{g}_aksam.jpg"], caption=ac, kaynaklar=asrc)
    if g in YORUM: rec(t, "20:30", "comment", ak, [], hedef_id=f"{t}_1930", mesaj=YORUM[g])
    rec(t, "21:00", "story", k, [f"{H}{g}_aksam_hikaye.jpg"])
json.dump(P, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plan.json"), "w"), ensure_ascii=False, indent=1)
print(len(P))
