import json, os
D = os.path.dirname(os.path.abspath(__file__))
SM = "<style>.word{font-size:%dpx;letter-spacing:-3px}</style>"
def sabah(g, no, kelime, tur, eski, dil1, teaser, s2, s3, s4, s5):
    out = [{"tip": "kapak", "ad": g+"_sabah_1"}]
    for i, (et, bas, met, nt) in enumerate([s2, s3, s4], start=2):
        x = {"tip": "metin", "ad": f"{g}_sabah_{i}", "etiket": et, "sayfa": f"{i} / 5", "baslik": bas, "metin": met}
        if nt: x["not"] = nt
        out.append(x)
    bas, met, nt = s5
    out.append({"tip": "metin", "ad": g+"_sabah_5", "etiket": "DÜNKÜ SORUNUN CEVABI", "sayfa": "5 / 5",
                "baslik": bas, "metin": met, "not": nt, "sag": "KAYDET ✦"})
    return {"id": g, "no": no, "kelime": kelime, "tur": tur, "eski": eski, "dil1": dil1, "dil2": "TÜRKÇE",
            "teaser": teaser, "dosyalar": out}
def ogle(g, soru, sec, kelime, alt="Cevap yarın sabah, yeni gönderide."):
    return {"tip": "story", "ad": g+"_ogle_hikaye", "etiket": "YARININ KELİMESİ", "soru": soru,
            "secenekler": sec, "alt": alt, "kelime": kelime}
def gece(g, soru, sec, dogru, ad):
    return {"tip": "story", "ad": g+"_aksam_hikaye", "etiket": "BUGÜN ÖĞRENDİK", "soru": soru,
            "secenekler": sec, "alt": f"{ad} hikâyesi profilde ↑", "dogru": dogru}
def metin(g, et, bas, met, nt):
    return {"tip": "metin", "ad": g+"_aksam", "etiket": et, "sayfa": "", "baslik": bas, "metin": met, "not": nt, "sag": "KAYDET ✦"}
def kucuk(k, px):
    return f'<span style="font-size:{px}px">{k}</span>'

G = {}
# PZT tebeşir
d = sabah("pzt", "031", "tebeşir", "isim · yazı tahtası kalemi" + SM % 215, "tabāşīr", "FARSÇA",
  "Tahtaya yazı yazan bu beyaz çubuğun adı, uzak bir yoldan geliyor.",
  ("KÖKÜ", "Farsçadan", "Türkçeye Farsça <em>tabāşīr</em>'den geçti.", "1501'de “tebāşir”, 1680'de “tebeşir” biçimiyle kayıtlı."),
  ("DAHA GERİSİ", "Hint izi", "Kaynaklar kelimeyi Sanskritçe <em>tvakṣīrā</em>'ya bağlar.", "Bu kelime “şeker kamışı özü” olarak açıklanır."),
  ("YOLCULUK", "Hindistan'dan sınıfa", "Sanskritçeden Farsçaya, Farsçadan <em>Türkçeye</em>.", "Bu hafta: Sanskritçeden Fransızcaya yedi yolculuk."),
  ("Cevap: B, Farsça", "<em>Tebeşir</em>, Farsça <em>tabāşīr</em>'den geliyor.", "Kara tahta mı, beyaz tahta mı?"))
d["dosyalar"] += [
  ogle("pzt", "<i>Fındık</i> adını hangi bölgeden alıyor?", [["A", "Karadeniz"], ["B", "Akdeniz"], ["C", "Ege"]], "fındık"),
  {"tip": "soru", "ad": "pzt_aksam", "etiket": "HANGİSİ TÜRKÇE?", "sayfa": "", "baslik": "Yalnızca biri Türkçe",
   "metin": "Üçü de evde. Hangisi aslen Türkçe?", "secenekler": [["A", "kibrit"], ["B", "kaymak"], ["C", "sabun"]]},
  gece("pzt", "<i>Tebeşir</i> Türkçeye hangi dilden geldi?", [["A", "Farsça"], ["B", "Fransızca"], ["C", "Yunanca"]], "A", "Tebeşirin")]
G["pzt"] = d
# SAL fındık
d = sabah("sal", "032", "fındık", "isim · sert kabuklu yemiş", "pontikón", "YUNANCA",
  "Karadeniz'in simgesi; adı da Karadeniz'den, ama Yunanca.",
  ("KÖKÜ", "Pontus yemişi", "Yunanca <em>(káryon) pontikón</em>: “Pontus'a ait yemiş”.", "Pontus, Karadeniz'in güney kıyılarının eski adı."),
  ("YOLCULUK", "Farsçadan Arapçaya", "Orta Farsçada <em>pondik</em>, Arapçada <em>bunduq, funduq</em>.", "Türkçeye Arapçadan geçti."),
  ("BONUS", "Fındık ve tüfek", "Arapça <em>bunduq</em>, fındık biçimli küçük taş ve saçmaların da adı oldu.", "Arapçada tüfeğe bunduqiyya denmesi buradan."),
  ("Cevap: A, Karadeniz", "<em>Fındık</em>, “Pontus yemişi”; Pontus da Karadeniz kıyısı.", "Fındık mı, fıstık mı?"))
d["dosyalar"] += [
  ogle("sal", "<i>Kaplumbağa</i>'nın adında hangi hayvan saklı?", [["A", "Kurbağa"], ["B", "Balık"], ["C", "Yılan"]], kucuk("kaplumbağa", 150)),
  metin("sal", "GÖÇMEN KELİMELER", "Türk dillerinden Rusçaya",
        "<em>kerpiç</em> ⟶ <i>kirpich</i> (tuğla)<br><em>başmak</em> ⟶ <i>bashmak</i> (ayakkabı)<br><em>baş</em> ⟶ <i>bashka</i> (kafa)",
        "Üçü de Türk dillerinden Rusçaya geçmiş kelimeler."),
  gece("sal", "<i>Fındık</i>'ın adı hangi bölgeden?", [["A", "Karadeniz (Pontus)"], ["B", "Kafkasya"], ["C", "İç Anadolu"]], "A", "Fındığın")]
G["sal"] = d
# ÇAR kaplumbağa
d = sabah("car", "033", "kaplumbağa", "isim · sürüngen" + SM % 150, "kaplu baka", "ESKİ TÜRKÇE",
  "Evini sırtında taşıyan hayvanın adı, aslında bir benzetme.",
  ("KÖKÜ", "İki kelime", "<em>kaplu</em> “kaplı, kabuklu” + <em>baka</em>.", "Eski Türkçede baka “kurbağa” demekti."),
  ("BENZETME", "Kabuklu kurbağa", "Yani kaplumbağa: “<em>kaplı bağa</em>”.", "Kurbağa da aynı kelimeden: kuru baka, “çıplak bağa”."),
  ("BONUS", "Bağa gözlük", "<em>Bağa</em>, 14. yüzyıldan beri kaplumbağa kabuğu anlamında da kullanılıyor.", "Bağa tarak, bağa çerçeve: kabuktan yapılan eşyalar."),
  ("Cevap: A, kurbağa", "<em>Kaplumbağa</em>, “kaplı bağa”; bağa eskiden kurbağa demekti.", "Kaplumbağayı en son nerede gördünüz?"))
d["dosyalar"] += [
  ogle("car", "<i>Satranç</i>'ın kökü hangi dilde?", [["A", "Arapça"], ["B", "Sanskritçe"], ["C", "Yunanca"]], "satranç"),
  metin("car", "YANLIŞ BİLİNENLER", "Şöför mü, şoför mü?",
        "Doğrusu <em>şoför</em>.<br>Fransızca <i>chauffeur</i>: “ateşçi”.",
        "Fransızca chauffer “ısıtmak” fiilinden. İlk otomobiller buharla çalışıyordu; sürücüye ateşçi adı böyle verildi."),
  gece("car", "<i>Kaplumbağa</i>'daki <i>baka</i> ne demekti?", [["A", "Kurbağa"], ["B", "Kabuk"], ["C", "Yavaş"]], "A", "Kaplumbağanın")]
G["car"] = d
# PER satranç
d = sabah("per", "034", "satranç", "isim · tahta oyunu" + SM % 215, "caturaṅga", "SANSKRİTÇE",
  "Dünyanın en eski oyunlarından birinin adı, bir ordudan.",
  ("KÖKÜ", "Dört unsur", "Sanskritçe <em>caturaṅga</em>: “dört unsurlu”, yani ordu.", "Filler, atlar, savaş arabaları, piyadeler: ordunun dört kolu."),
  ("YOLCULUK", "Hindistan'dan batıya", "Farsçada <em>çatrang</em>, Arapçada <em>şatranc</em>.", "Türkçeye bu yoldan geldi."),
  ("BONUS", "Avrupa'da şah", "İtalyanca <em>scacchi</em>, Almanca <em>Schach</em>: Farsça şah'tan.", "İspanyolca ajedrez ise Arapça eş-şatranc'tan."),
  ("Cevap: B, Sanskritçe", "<em>Satranç</em>, Sanskritçe <em>caturaṅga</em> “dört unsurlu ordu”dan.", "Satranç mı, tavla mı?"))
d["dosyalar"] += [
  ogle("per", "<i>Defter</i> ilk olarak neydi?", [["A", "İşlenmiş deri"], ["B", "Papirüs"], ["C", "Taş tablet"]], "defter"),
  metin("per", "DEYİMİN ASLI", "Dut yemiş bülbüle dönmek", "Anlamı: <em>susup kalmak</em>, diyecek söz bulamamak.",
        "Kökeni kesin değil; halk arasında bülbülün dut yiyince ötemediği anlatılır."),
  gece("per", "<i>Caturaṅga</i>'nın dört unsuru neydi?", [["A", "Ordunun kolları"], ["B", "Mevsimler"], ["C", "Yönler"]], "A", "Satrancın")]
G["per"] = d
# CUM defter
d = sabah("cum", "035", "defter", "isim · yazı kâğıtları", "diphthéra", "YUNANCA",
  "Okul çantasının vazgeçilmezi, adını bir hayvan postundan alıyor.",
  ("KÖKÜ", "İşlenmiş deri", "Yunanca <em>diphthéra</em>: “tabaklanmış deri”.", "Kâğıttan önce yazı için işlenmiş deri kullanılırdı."),
  ("YOLCULUK", "İran yoluyla", "Kelime İran yoluyla Arapçaya, oradan <em>Türkçeye</em> geçti.", "Farsça ve Arapça biçimi: daftar."),
  ("BONUS", "Deriden kâğıda", "Malzeme değişti, ad kaldı: bugün <em>defter</em> kâğıttan.", "Yunanca kelimenin kendi kökeni ise tam bilinmiyor."),
  ("Cevap: A, deri", "<em>Defter</em>, Yunanca <em>diphthéra</em> “işlenmiş deri”den.", "Çizgili mi, kareli mi?"))
d["dosyalar"] += [
  ogle("cum", "<i>Kanarya Adaları</i>'nın adının hangi hayvandan geldiği söylenir?", [["A", "Kanarya kuşu"], ["B", "Köpek"], ["C", "Fok"]], "kanarya"),
  metin("cum", "AYNI KÖKTEN", "Tek kök: d-r-s", "<em>ders, medrese,<br>müderris, tedris</em>",
        "Arapça d-r-s kökü “okumak, öğrenmek” demek. Medrese “ders yeri”, müderris “ders veren”."),
  gece("cum", "<i>Defter</i>'in Yunanca aslı ne demek?", [["A", "İşlenmiş deri"], ["B", "Yaprak"], ["C", "Kamış"]], "A", "Defterin")]
G["cum"] = d
# CMT kanarya
d = sabah("cmt", "036", "kanarya", "isim · ötücü kuş" + SM % 210, "canario", "İSPANYOLCA",
  "Sarı, ötücü bir kuş; adının ardında ise bir köpek olabilir.",
  ("KÖKÜ", "Adalardan", "Kuş adını <em>Kanarya Adaları</em>'ndan aldı: İspanyolca <em>canario</em>.", "Yani kuş adalara değil, adalar kuşa ad verdi."),
  ("ADALAR", "Köpek adaları?", "Latince <em>Canaria</em>, <em>canis</em> “köpek” kelimesine bağlanır.", "Plinius'a dayanan rivayete göre adalarda iri köpekler varmış."),
  ("BAŞKA GÖRÜŞ", "Kesin değil", "Bazı kaynaklar adı adalarda yaşayan bir <em>halkın</em> adına bağlar.", "Adaların adı tartışmalı; kuşunki değil."),
  ("Cevap: B, köpek", "Adaların adı Latince <em>canis</em> “köpek”e bağlanır.", "Evde kuş besler misiniz?"))
d["dosyalar"] += [
  ogle("cmt", "<i>Dantel</i>'in Fransızca aslında hangi kelime saklı?", [["A", "Diş"], ["B", "Örümcek"], ["C", "Yaprak"]], "dantel"),
  {"tip": "soru", "ad": "cmt_aksam", "etiket": "HAFTANIN BÜYÜK QUIZ'İ", "sayfa": "", "baslik": "Biri öz Türkçe",
   "metin": "Bu haftanın kelimelerinden hangisi?", "secenekler": [["A", "lahana"], ["B", "kaplumbağa"], ["C", "tarçın"], ["D", "ıstakoz"]]},
  gece("cmt", "<i>Kanarya</i> kuşu adını nereden alıyor?", [["A", "Adalardan"], ["B", "Sesinden"], ["C", "Renginden"]], "A", "Kanaryanın")]
G["cmt"] = d
# PAZ dantel
d = sabah("paz", "037", "dantel", "isim · ince delikli örgü", "dentelle", "FRANSIZCA",
  "İncecik, delikli bir örgü; adının içinde bir diş saklı.",
  ("KÖKÜ", "Küçük diş", "Fransızca <em>dentelle</em>: <em>dent</em> “diş” + küçültme eki.", "Daha gerisi Latince dens, “diş”."),
  ("NEDEN DİŞ?", "Diş diş motifler", "Adını <em>diş benzeri</em> ince motiflerinden aldığı açıklanır.", None),
  ("ESKİ KAYIT", "Önce “dantela”", "Türkçede önce <em>dantela</em>, sonra <em>dantel</em> biçimiyle kayıtlı.", "Bilinen ilk kaydı 1892 tarihli bir terim sözlüğünde."),
  ("Cevap: A, diş", "<em>Dantel</em>, Fransızca <em>dentelle</em> “küçük diş”ten.", "Yarın yeni hafta, yeni kelimeler. Takipte kal."))
d["dosyalar"] += [
  ogle("paz", "<i>Kiraz</i> Türkçeye hangi dilden geldi?", [["A", "Yunanca"], ["B", "Farsça"], ["C", "Arapça"]], "kiraz",
       alt="Cevap pazartesi sabahı, yeni gönderide."),
  {"tip": "metin", "ad": "paz_aksam", "etiket": "HAFTANIN ÖZETİ", "sayfa": "14 – 20 ARALIK", "baslik": "Bu haftanın 14 kelimesi",
   "metin": "<div style=\"display:grid;grid-template-columns:1fr 1fr;column-gap:40px;font-size:34px;line-height:1.55\"><div><em>tebeşir</em> Farsça<br><em>fındık</em> Yunanca<br><em>kaplumbağa</em> Türkçe<br><em>satranç</em> Sanskritçe<br><em>defter</em> Yunanca<br><em>kanarya</em> İspanyolca<br><em>dantel</em> Fransızca</div><div><em>lahana</em> Yunanca<br><em>zencefil</em> Sanskritçe<br><em>takvim</em> Arapça<br><em>tarçın</em> Farsça<br><em>mürekkep</em> Arapça<br><em>ıstakoz</em> Yunanca<br><em>bilezik</em> Türkçe</div></div>",
   "not": "Hangisi seni en çok şaşırttı?", "sag": "KAYDET ✦"},
  gece("paz", "<i>Dentelle</i>'deki <i>dent</i> ne demek?", [["A", "Diş"], ["B", "İplik"], ["C", "Delik"]], "A", "Dantelin")]
G["paz"] = d
for k, v in G.items():
    json.dump(v, open(os.path.join(D, k + ".json"), "w"), ensure_ascii=False, indent=1)
print("ok")
