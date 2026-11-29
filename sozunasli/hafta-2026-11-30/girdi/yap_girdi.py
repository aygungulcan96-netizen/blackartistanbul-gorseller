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

G = {}
# PZT çarşı
d = sabah("pzt", "017", "çarşı", "isim · alışveriş yeri", "čārsū", "FARSÇA",
  "Alışverişe çıktığımız yerin adı, aslında bir yol ağzını anlatıyor.",
  ("KÖKÜ", "Dört taraf", "Farsça <em>çār</em> “dört” + <em>sū</em> “yön, taraf”.", None),
  ("ANLAM", "Dörtyoldan pazara", "İlk anlamı <em>dörtyol ağzı</em>; sonra dükkânların sıralandığı yer.", "Biçim de yolda değişti: çārsū ⟶ çārşū ⟶ çarşı."),
  ("BU HAFTA", "Yedi gün, yedi yolculuk", "Farsçadan Rusçaya, Portekiz'den Hindistan'a. Her sabah bir kelime.", "Kaydet, hafta sonunda tekrar bak."),
  ("Cevap: A, dört taraf", "<em>Çarşı</em>, Farsça <em>çārsū</em>: “dört yön”, yani dörtyol ağzı.", "Sizin çarşınız hangi yolların kesiştiği yerde?"))
d["dosyalar"] += [
  ogle("pzt", "<i>Portakal</i> adını nereden alıyor?", [["A", "Bir ülkeden"], ["B", "Bir renkten"], ["C", "Bir ağaçtan"]], "portakal"),
  {"tip": "soru", "ad": "pzt_aksam", "etiket": "HANGİSİ TÜRKÇE?", "sayfa": "", "baslik": "Yalnızca biri Türkçe",
   "metin": "Üçü de ısıtır. Hangisi aslen Türkçe?", "secenekler": [["A", "fırın"], ["B", "ocak"], ["C", "mangal"]]},
  gece("pzt", "<i>Çarşı</i>'daki <i>çār</i> ne demek?", [["A", "Pazar"], ["B", "Dört"], ["C", "Yol"]], "B", "Çarşının")]
G["pzt"] = d
# SAL portakal
d = sabah("sal", "018", "portakal", "isim · turunçgil meyvesi" + SM % 200, "Portogallo", "YER ADI",
  "Kış sofralarının meyvesi, adını bir ülkeden alıyor.",
  ("KÖKÜ", "Portekiz'den", "Kelime, ülke adı <em>Portekiz</em>'den (İtalyanca <em>Portogallo</em>) türedi.", "Türkçedeki ilk kaydında “Portekiz turuncu” diye geçiyor."),
  ("YOLCULUK", "Çin'den Avrupa'ya", "Tatlı portakalı 16. yüzyılda Avrupa'ya <em>Portekizli tüccarlar</em> getirdi.", "Meyve, onu getirenlerin adını aldı."),
  ("BONUS", "Komşularda da Portekiz", "Yunanca <em>portokáli</em>, Arapça <em>burtuqāl</em>, Farsça <em>porteghāl</em>.", "Hepsinde aynı ülkenin adı var."),
  ("Cevap: A, bir ülkeden", "<em>Portakal</em>, kelimesi kelimesine “Portekiz meyvesi”.", "Sofranızdaki hangi meyveyi merak ediyorsunuz?"))
d["dosyalar"] += [
  ogle("sal", "<i>Kaşkol</i> aslında ne demek?", [["A", "Boynu saklayan"], ["B", "Sıcak yün"], ["C", "Kış atkısı"]], "kaşkol"),
  metin("sal", "GÖÇMEN KELİMELER", "Türkçeden dünyaya",
        "<em>kara taş</em> ⟶ <i>karandaş</i> (Rusça)<br><em>alma</em> ⟶ <i>alma</i> (Macarca)<br><em>kaşık</em> ⟶ <i>kašika</i> (Sırpça)",
        "Rusçada karandaş “kurşun kalem”: kara taş, yani grafit. Macarca alma “elma”, Eski Türkçeden."),
  gece("sal", "<i>Portakal</i> adını hangi ülkeden alıyor?", [["A", "İspanya"], ["B", "Portekiz"], ["C", "Çin"]], "B", "Portakalın")]
G["sal"] = d
# ÇAR kaşkol
d = sabah("car", "019", "kaşkol", "isim · boyun atkısı", "cache-col", "FRANSIZCA",
  "Kışın boynumuza sardığımız şeyin adı, ne işe yaradığını söylüyor.",
  ("KÖKÜ", "Boyun saklayan", "Fransızca <em>cacher</em> “saklamak, örtmek” + <em>col</em> “boyun”.", None),
  ("ANLAM", "Kelimesi kelimesine", "<em>cache-col</em>: “boynu örten”, yani boyunluk.", "Türkçede ilk kayıtlarından biri Ahmet Rasim'in Şehir Mektupları'nda."),
  ("KULLANIM", "Atkı mı, kaşkol mu?", "İkisi de boyna sarılır; biri Fransızcadan geldi, öteki Türkçe.", "Sizin evde hangisi denir?"),
  ("Cevap: A, boynu saklayan", "<em>Kaşkol</em>, Fransızca <em>cache-col</em>: “boynu saklayan”.", "Yarın öz Türkçe bir kelime var. Takipte kal."))
d["dosyalar"] += [
  ogle("car", "<i>Oğlak</i> hangi kelimeyle akraba?", [["A", "Oğul"], ["B", "Ağıl"], ["C", "Olgun"]], "oğlak"),
  metin("car", "YANLIŞ BİLİNENLER", "İstanbul “İslambol” mu?",
        "Adın “İslam'ı bol” anlamındaki <em>İslambol</em>'dan geldiği sanılır. Oysa kaynağı Orta Yunanca <em>eis tin polin</em>: “şehre”.",
        "İslambol, sonradan yapılmış bir kelime oyunu."),
  gece("car", "<i>Kaşkol</i>'daki <i>col</i> ne demek?", [["A", "Boyun"], ["B", "Yün"], ["C", "Soğuk"]], "A", "Kaşkolün")]
G["car"] = d
# PER oğlak
d = sabah("per", "020", "oğlak", "isim · keçi yavrusu", "oğul + -ak", "ESKİ TÜRKÇE",
  "Kökü de eki de bizim: öz Türkçe bir kelime.",
  ("KÖKÜ", "Küçük yavru", "<em>oğul</em> “yavru, evlat” + küçültme eki <em>-ak</em>: “yavrucuk”.", None),
  ("ESKİ KAYIT", "1070'ten beri", "Divanü Lügati't-Türk'te “yavrucuk, özellikle <em>keçi yavrusu</em>” anlamıyla geçer.", None),
  ("AYNI KÖKTEN", "Oğlan ile oğlak kardeş", "<em>Oğlan</em> da aynı <em>oğul</em> kökünden; yalnızca ekleri farklı.", "Gökyüzünde de bir oğlak var: Oğlak burcu, Oğlak Dönencesi."),
  ("Cevap: A, oğul", "<em>Oğlak</em> ile <em>oğul</em> aynı kökten: oğul + -ak.", "Öz Türkçe hangi kelimeyi merak ediyorsunuz?"))
d["dosyalar"] += [
  ogle("per", "<i>Semaver</i> aslında ne demek?", [["A", "Kendi kaynayan"], ["B", "Çay kazanı"], ["C", "Gümüş kap"]], "semaver"),
  metin("per", "DEYİMİN ASLI", "Kazan kaldırmak", "Anlamı: topluca <em>baş kaldırmak</em>, karşı çıkmak.",
        "Yeniçeriler isyana niyetlenince ocak kazanlarını meydana çıkarır, padişahın gönderdiği yemeği reddederdi."),
  gece("per", "<i>Oğlak</i>'taki <i>-ak</i> eki ne katıyor?", [["A", "Küçültme"], ["B", "Çoğul"], ["C", "Olumsuzluk"]], "A", "Oğlağın")]
G["per"] = d
# CUM semaver
d = sabah("cum", "021", "semaver", "isim · çay kazanı" + SM % 210, "samovár", "RUSÇA",
  "Çayı kaynatan bu kabın adı, kendini anlatıyor.",
  ("KÖKÜ", "Kendi kendine", "Rusça <em>samo-</em> “kendi” + <em>varít'</em> “kaynatmak, pişirmek”.", None),
  ("ANLAM", "Kendi kaynayan", "<em>samovár</em>: suyu kendi kendine kaynatan kap.", "Türkçedeki ilk kayıtlarından biri 1899 tarihli."),
  ("BONUS", "Farsçada da var", "Kelime Rusçadan Farsçaya da geçti: <em>samāvar</em>.", "Çayın yolu, semaverin yoluyla kesişti."),
  ("Cevap: A, kendi kaynayan", "<em>Semaver</em>, Rusça <em>samovár</em>: “kendi kaynayan”.", "Sizin evde semaver var mı?"))
d["dosyalar"] += [
  ogle("cum", "<i>Kestane</i> Türkçeye hangi dilden geldi?", [["A", "Yunanca"], ["B", "Farsça"], ["C", "Arapça"]], "kestane"),
  metin("cum", "AYNI KÖKTEN", "Tek kök: hāne", "<em>hastane, eczane, postane,<br>kütüphane, meyhane, kahvehane</em>",
        "Farsça <em>hāne</em> “ev”. Hastane, “hastahane”nin kısalmışı: hastaların evi."),
  gece("cum", "<i>Semaver</i>'deki <i>samo-</i> ne demek?", [["A", "Kendi"], ["B", "Su"], ["C", "Çay"]], "A", "Semaverin")]
G["cum"] = d
# CMT kestane
d = sabah("cmt", "022", "kestane", "isim · kış yemişi" + SM % 210, "kástanon", "YUNANCA",
  "Kış sokaklarının kokusu, adını Yunancadan alıyor.",
  ("KÖKÜ", "Yunancadan", "Yunanca <em>kastánea</em>, <em>kástanon</em>: “kestane”.", "Latince castanea da aynı kelimeden."),
  ("ESKİ KAYIT", "1300'lerden beri", "Türkçedeki ilk kaydı Codex Cumanicus'ta: <em>kastana</em>.", None),
  ("TARTIŞMA", "Yer adı mı, ağaç mı?", "Eski Yunanlar kelimeyi Kastana adlı yerlere bağladı.", "Bugün daha çok, yerlerin adını ağaçtan aldığı düşünülüyor."),
  ("Cevap: A, Yunanca", "<em>Kestane</em>, Yunanca <em>kástanon</em>'dan geliyor.", "Kestane kebap mı, kestane şekeri mi?"))
d["dosyalar"] += [
  ogle("cmt", "<i>Hindi</i> adını nereden alıyor?", [["A", "Hindistan"], ["B", "Amerika"], ["C", "Türkiye"]], "hindi"),
  {"tip": "soru", "ad": "cmt_aksam", "etiket": "HAFTANIN BÜYÜK QUIZ'İ", "sayfa": "", "baslik": "Biri öz Türkçe",
   "metin": "Bu haftanın kelimelerinden hangisi?", "secenekler": [["A", "semaver"], ["B", "oğlak"], ["C", "kaşkol"], ["D", "çarşı"]]},
  gece("cmt", "<i>Kestane</i> ile aynı kökten Latince kelime?", [["A", "castanea"], ["B", "castellum"], ["C", "cassata"]], "A", "Kestanenin")]
G["cmt"] = d
# PAZ hindi
d = sabah("paz", "023", "hindi", "isim · kümes hayvanı", "hindī", "ARAPÇA",
  "Bu kuşun adı Türkçede Hindistan'ı, İngilizcede Türkiye'yi gösteriyor.",
  ("KÖKÜ", "Hintli", "Arapça ve Farsça <em>hindī</em>: “Hint'e ait, Hintli”.", None),
  ("YANLIŞ ADRES", "Batı Hint Adaları", "Kuş Amerika'dan geldi; Amerika o zaman <em>“Hint”</em> sanılıyordu.", "Fransızca dinde de “Hint tavuğu”ndan."),
  ("BONUS", "İngilizcede Türkiye", "İngilizce <em>turkey</em> önce Osmanlı toprakları üzerinden gelen beç tavuğunun adıydı.", "Amerika kuşu onunla karıştırıldı, adı ona geçti."),
  ("Cevap: A, Hindistan", "<em>Hindi</em> “Hintli” demek; kuş ise aslında Amerikalı.", "Yarın yeni hafta, yeni kelimeler. Takipte kal."))
d["dosyalar"] += [
  ogle("paz", "<i>Ispanak</i> Türkçeye hangi dilden geldi?", [["A", "İspanyolca"], ["B", "Farsça"], ["C", "Latince"]], "ıspanak",
       alt="Cevap pazartesi sabahı, yeni gönderide."),
  {"tip": "metin", "ad": "paz_aksam", "etiket": "HAFTANIN ÖZETİ", "sayfa": "30 KASIM – 6 ARALIK", "baslik": "Bu haftanın 14 kelimesi",
   "metin": "<div style=\"display:grid;grid-template-columns:1fr 1fr;column-gap:40px;font-size:36px;line-height:1.55\"><div><em>çarşı</em> Farsça<br><em>portakal</em> Portekiz<br><em>kaşkol</em> Fransızca<br><em>oğlak</em> Türkçe<br><em>semaver</em> Rusça<br><em>kestane</em> Yunanca<br><em>hindi</em> Hindistan</div><div><em>anahtar</em> Yunanca<br><em>haki</em> Farsça<br><em>salata</em> Venedikçe<br><em>divan</em> Farsça<br><em>kaymak</em> Türkçe<br><em>mandalina</em> Portekizce<br><em>kibrit</em> Arapça</div></div>",
   "not": "Hangisi seni en çok şaşırttı?", "sag": "KAYDET ✦"},
  gece("paz", "İngilizcede <i>hindi</i>'nin adı ne?", [["A", "turkey"], ["B", "india"], ["C", "peru"]], "A", "Hindinin")]
G["paz"] = d
for k, v in G.items():
    json.dump(v, open(os.path.join(D, k + ".json"), "w"), ensure_ascii=False, indent=1)
print("ok")
