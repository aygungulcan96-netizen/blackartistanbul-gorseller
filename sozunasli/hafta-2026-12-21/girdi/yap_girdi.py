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

# PZT kiraz
d = sabah("pzt", "038", "kiraz", "isim · meyve", "kerásion", "YUNANCA",
  "Yazın ilk meyvelerinden; adı Yunancadan geliyor.",
  ("KÖKÜ", "Yunancadan", "Yunanca <em>kerásion</em>: “kiraz”.", "Eski Yunanca kérasos “kiraz ağacı”nın küçültmesi."),
  ("GİRESUN", "Kerasus rivayeti", "Giresun'un eski adı <em>Kerasus</em>'un kirazdan geldiği anlatılır.", "Başka açıklamalar da var; kesin değil."),
  ("BONUS", "Avrupa'da kiraz", "İngilizce <em>cherry</em>, Fransızca <em>cerise</em>: aynı Yunanca kökten.", "Latince üzerinden Batı dillerine yayıldı."),
  ("Cevap: A, Yunanca", "<em>Kiraz</em>, Yunanca <em>kerásion</em>'dan geliyor.", "Kiraz mı, vişne mi?"))
d["dosyalar"] += [
  ogle("pzt", "<i>Robot</i> kelimesi ilk hangi dilde doğdu?", [["A", "İngilizce"], ["B", "Çekçe"], ["C", "Almanca"]], "robot"),
  {"tip": "soru", "ad": "pzt_aksam", "etiket": "HANGİSİ TÜRKÇE?", "sayfa": "", "baslik": "Yalnızca biri Türkçe",
   "metin": "Üçü de mutfakta. Hangisi aslen Türkçe?", "secenekler": [["A", "kazan"], ["B", "tencere"], ["C", "tava"]]},
  gece("pzt", "<i>Kiraz</i> Türkçeye hangi dilden geldi?", [["A", "Yunanca"], ["B", "Arapça"], ["C", "Farsça"]], "A", "Kirazın")]
G["pzt"] = d
# SAL robot
d = sabah("sal", "039", "robot", "isim · makine insan", "robota", "ÇEKÇE",
  "Geleceğin kelimesi gibi duruyor; ama kökü angaryadan geliyor.",
  ("KÖKÜ", "Angarya", "Çekçe <em>robota</em>: “angarya, zorunlu iş”.", "Eski Slavca rabota ile ilişkili."),
  ("TİYATRO", "1920: R.U.R.", "Karel Čapek'in oyunu yapay işçilere <em>robot</em> adını verdi.", "Čapek, kelimeyi kardeşi Josef'in bulduğunu söyler."),
  ("TÜRKÇEDE", "1927'den beri", "Oyunun Türkçe çevirisi <em>1927</em>'de yayımlandı.", "Kelime Batı dilleri üzerinden yerleşti."),
  ("Cevap: B, Çekçe", "<em>Robot</em>, Çekçe <em>robota</em> “angarya”dan.", "Robot süpürgeniz var mı?"))
d["dosyalar"] += [
  ogle("sal", "<i>Ütü</i> kelimesinin kökü hangi dilde?", [["A", "Fransızca"], ["B", "Türkçe"], ["C", "Farsça"]], "ütü"),
  metin("sal", "GÖÇMEN KELİMELER", "Türk dillerinden Macarcaya",
        "<em>arpa</em> ⟶ <i>árpa</i><br><em>öküz</em> ⟶ <i>ökör</i><br><em>deniz</em> ⟶ <i>tenger</i>",
        "Eski Ogur Türkçesinden geçtikleri için z yerine r var."),
  gece("sal", "<i>Robota</i> Çekçede ne demek?", [["A", "Angarya, zorunlu iş"], ["B", "Demir adam"], ["C", "Makine"]], "A", "Robotun")]
G["sal"] = d
# CAR ütü
d = sabah("car", "040", "ütü", "isim · giysi düzeltme aleti", "ütüg", "ESKİ TÜRKÇE",
  "Her evde var; adı bin yıllık bir Türkçe fiilden.",
  ("KÖKÜ", "Ateşe tutmak", "Eski Türkçe <em>üt-</em>: “ateşe tutmak, alazlamak”.", "Fiile +g eki gelince ütüg oldu; sonra g düştü."),
  ("KAŞGARLI", "Bin yıl önce", "<em>Divanü Lügati't-Türk</em> (1070'ler) ütüg'ü anlatır.", "Isıtılıp giysiye bastırılan, kırışıkları gideren bir demir."),
  ("BONUS", "Ol tonug ütidi", "Kaşgarlı'nın örneği: “O, <em>giysiyi</em> ütüledi.”", "Ton, Eski Türkçede “giysi” demekti."),
  ("Cevap: B, Türkçe", "<em>Ütü</em>, Eski Türkçe <em>üt-</em> fiilinden.", "Ütü yapmayı sever misiniz?"))
d["dosyalar"] += [
  ogle("car", "<i>Ananas</i>'ın adı hangi kıtadan?", [["A", "Afrika"], ["B", "Asya"], ["C", "Güney Amerika"]], "ananas"),
  metin("car", "YANLIŞ BİLİNENLER", "Herkez mi, herkes mi?",
        "Doğrusu <em>herkes</em>.<br>Farsça <i>her</i> + <i>kes</i> “kişi”.",
        "Yani “her kişi”. Kelimede z yok; herkez yazımı yanlış."),
  gece("car", "<i>Ütü</i> hangi fiilden geliyor?", [["A", "üt- “ateşe tutmak”"], ["B", "üz- “koparmak”"], ["C", "öt- “ses çıkarmak”"]], "A", "Ütünün")]
G["car"] = d
# PER ananas
d = sabah("per", "041", "ananas", "isim · tropik meyve", "nanas", "TUPİ-GUARANİ",
  "Tropik bir meyve; adı Güney Amerika'nın yerli dillerinden.",
  ("KÖKÜ", "Güney Amerika'dan", "Tupi-Guarani dilinde <em>nanas</em>; Portekizcede <em>ananás</em> oldu.", "Anlamının “mükemmel meyve” olduğu söylenir."),
  ("YOLCULUK", "Fransızca üzerinden", "Türkçeye Fransızca <em>ananas</em>'tan geçti.", "Türkçede 1892'den beri kayıtlı."),
  ("BONUS", "İngilizler farklı", "İngilizcede <em>pineapple</em>: önce “çam kozalağı” demekti.", "Meyveye bu ad 17. yüzyılda verildi."),
  ("Cevap: C, Güney Amerika", "<em>Ananas</em>, Tupi-Guarani dilinden geliyor.", "Pizzada ananas: evet mi, hayır mı?"))
d["dosyalar"] += [
  ogle("per", "<i>Konfeti</i> aslında neydi?", [["A", "Şekerleme"], ["B", "Kâğıt"], ["C", "Çiçek yaprağı"]], "konfeti"),
  metin("per", "DEYİMİN ASLI", "Kazan kaldırmak", "Anlamı: <em>ayaklanmak</em>, isyan etmek.",
        "Yeniçerilerin isyan ederken kazanlarını devirdiği anlatılır; bazı tarihçiler bu anlatıya ihtiyatla yaklaşır."),
  gece("per", "<i>Ananas</i> Türkçeye hangi dil üzerinden geldi?", [["A", "Fransızca"], ["B", "Arapça"], ["C", "İngilizce"]], "A", "Ananasın")]
G["per"] = d
# CUM konfeti
d = sabah("cum", "042", "konfeti", "isim · renkli kâğıt parçaları" + SM % 215, "confetti", "İTALYANCA",
  "Kutlamaların renkli yağmuru; adı ise tatlı bir şeyden.",
  ("KÖKÜ", "Bir şekerleme", "İtalyanca <em>confetto</em>: “şekerleme, badem şekeri”.", "Çoğulu confetti; kökü Latince confectum “hazırlanmış”."),
  ("KARNAVAL", "Şekerden kâğıda", "Karnavalda önce gerçek <em>şekerler</em> atılırdı.", "Sonra alçı topakları; 19. yüzyılda da kâğıt parçaları."),
  ("YOLCULUK", "İngilizce üzerinden", "Türkçeye İngilizce <em>confetti</em>'den geçti.", "Konfeksiyon da aynı Latince kökten."),
  ("Cevap: A, şekerleme", "<em>Konfeti</em>, İtalyanca <em>confetto</em> “şekerleme”den.", "Yılbaşında konfeti var mı?"))
d["dosyalar"] += [
  ogle("cum", "<i>Hırka</i>'nın Arapça aslı ne demek?", [["A", "Bez parçası"], ["B", "Sıcak"], ["C", "Yün"]], "hırka"),
  metin("cum", "AYNI KÖKTEN", "Tek kök: b-d-l", "<em>bedel, tebdil,<br>mübadele, aptal</em>",
        "Arapça b-d-l kökü “yerine koymak, değiştirmek”. Aptal, abdal'dan: gezgin dervişlerin adıydı."),
  gece("cum", "<i>Confetto</i> İtalyancada ne demek?", [["A", "Şekerleme"], ["B", "Kâğıt"], ["C", "Bayram"]], "A", "Konfetinin")]
G["cum"] = d
# CMT hırka
d = sabah("cmt", "043", "hırka", "isim · önü açık örgü giysi", "ḫirqa", "ARAPÇA",
  "Kışın omuzdaki sıcaklık; adı ise yırtık bir bezden.",
  ("KÖKÜ", "Bez parçası", "Arapça <em>ḫirqa</em>: “bez parçası, yama”.", "Kökü ḫ-r-q, “yırtmak, delmek”."),
  ("DERVİŞ", "Yamalı giysi", "Dervişlerin giydiği <em>yamalı</em> eski giysinin adıydı.", "Mavi hırkalar yol tozunu gizlerdi; sûfilere “ezrakpûş” denirdi."),
  ("BONUS", "Hırka-i Saâdet", "Topkapı Sarayı'nda saklanan <em>Hırka-i Saâdet</em>, Hz. Peygamber'e atfedilir.", "Hırka-i Şerif ise Fatih'teki camiye adını verir."),
  ("Cevap: A, bez parçası", "<em>Hırka</em>, Arapça <em>ḫirqa</em> “bez parçası”ndan.", "Hırka mı, kazak mı?"))
d["dosyalar"] += [
  ogle("cmt", "<i>Şampanya</i> adını nereden alıyor?", [["A", "Bir üzümden"], ["B", "Bir bölgeden"], ["C", "Bir keşişten"]], kucuk("şampanya", 170)),
  {"tip": "soru", "ad": "cmt_aksam", "etiket": "HAFTANIN BÜYÜK QUIZ'İ", "sayfa": "", "baslik": "Biri öz Türkçe",
   "metin": "Bu haftanın kelimelerinden hangisi?", "secenekler": [["A", "tavla"], ["B", "ütü"], ["C", "biber"], ["D", "robot"]]},
  gece("cmt", "<i>Hırka</i> eskiden kimin giysisiydi?", [["A", "Dervişlerin"], ["B", "Askerlerin"], ["C", "Denizcilerin"]], "A", "Hırkanın")]
G["cmt"] = d
# PAZ şampanya
d = sabah("paz", "044", "şampanya", "isim · köpüklü şarap" + SM % 180, "champagne", "FRANSIZCA",
  "Yılbaşı masasının köpüklü içkisi; adı bir ovadan.",
  ("KÖKÜ", "Bir bölge", "Fransızca <em>champagne</em>: adını <em>Champagne</em> bölgesinden alır.", "Bölge Fransa'nın kuzeydoğusunda."),
  ("BÖLGE", "Ova, düzlük", "Bölgenin adı Latince <em>campania</em>: “ova, düz arazi”.", "Kökü Latince campus, “tarla, ova”."),
  ("AİLE", "Kampanya da kardeş", "<em>Kampanya</em> ve İtalya'daki <em>Campania</em> da aynı kökten.", "Türkçede 1887'de Araba Sevdası'nda geçer."),
  ("Cevap: B, bir bölgeden", "<em>Şampanya</em>, Fransa'daki <em>Champagne</em> bölgesinin adı.", "Yarın yeni hafta, yeni kelimeler. Takipte kal."))
d["dosyalar"] += [
  ogle("paz", "<i>Nar</i> Türkçeye hangi dilden geldi?", [["A", "Arapça"], ["B", "Farsça"], ["C", "Yunanca"]], "nar",
       alt="Cevap pazartesi sabahı, yeni gönderide."),
  {"tip": "metin", "ad": "paz_aksam", "etiket": "HAFTANIN ÖZETİ", "sayfa": "21 – 27 ARALIK", "baslik": "Bu haftanın 14 kelimesi",
   "metin": "<div style=\"display:grid;grid-template-columns:1fr 1fr;column-gap:40px;font-size:34px;line-height:1.55\"><div><em>kiraz</em> Yunanca<br><em>robot</em> Çekçe<br><em>ütü</em> Türkçe<br><em>ananas</em> Tupi-Guarani<br><em>konfeti</em> İtalyanca<br><em>hırka</em> Arapça<br><em>şampanya</em> Fransızca</div><div><em>fırtına</em> Latince<br><em>biber</em> Sanskritçe<br><em>tersane</em> Arapça<br><em>tavla</em> Latince<br><em>pusula</em> İtalyanca<br><em>kurultay</em> Moğolca<br><em>hediye</em> Arapça</div></div>",
   "not": "Hangisi seni en çok şaşırttı?", "sag": "KAYDET ✦"},
  gece("paz", "<i>Champagne</i> bölgesinin adı ne demek?", [["A", "Ova, düzlük"], ["B", "Üzüm bağı"], ["C", "Köpük"]], "A", "Şampanyanın")]
G["paz"] = d
for k, v in G.items():
    json.dump(v, open(os.path.join(D, k + ".json"), "w"), ensure_ascii=False, indent=1)
print("ok")
