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

# PZT nar
d = sabah("pzt", "045", "nar", "isim · meyve", "anār", "FARSÇA",
  "Yılbaşı sofralarının kırmızı yıldızı; adı Farsçadan geliyor.",
  ("KÖKÜ", "Farsçadan", "Farsça <em>nār</em> ya da <em>anār</em>: “nar”.", "Orta Farsçada da var; daha gerisi belirsiz."),
  ("YILBAŞI", "Kapı önünde nar", "Yılbaşında kapı önünde <em>nar kırmak</em> bugün Türkiye'de yaygın.", "Yeni sayılabilecek bir gelenek; Rum ve Ermeni geleneklerinde de anılır."),
  ("BONUS", "Bereketin simgesi", "Çok taneli olduğu için birçok kültürde <em>bereket</em> simgesi sayılır.", "Saçılan taneler bolluk dileği diye yorumlanır."),
  ("Cevap: B, Farsça", "<em>Nar</em>, Farsça <em>nār / anār</em>'dan geliyor.", "Sizde yılbaşında nar kırılır mı?"))
d["dosyalar"] += [
  ogle("pzt", "<i>Mendil</i> Türkçeye hangi dilden geldi?", [["A", "Arapça"], ["B", "Fransızca"], ["C", "Farsça"]], "mendil"),
  {"tip": "soru", "ad": "pzt_aksam", "etiket": "HANGİSİ TÜRKÇE?", "sayfa": "", "baslik": "Yalnızca biri Türkçe",
   "metin": "Üçü de sofrada. Hangisi aslen Türkçe?", "secenekler": [["A", "şerbet"], ["B", "ayran"], ["C", "tava"]]},
  gece("pzt", "<i>Nar</i> Türkçeye hangi dilden geldi?", [["A", "Arapça"], ["B", "Farsça"], ["C", "Yunanca"]], "B", "Narın")]
G["pzt"] = d
# SAL mendil
d = sabah("sal", "046", "mendil", "isim · el bezi", "mindīl", "ARAPÇA",
  "Cebimizdeki küçük bez; yolculuğu Roma'dan başlıyor.",
  ("KÖKÜ", "Arapçadan", "Arapça <em>mindīl</em>: “peçete, peşkir”.", "Türkçede ilk kayıt 1341 tarihli bir çeviri metinde."),
  ("ROMA", "Latince el bezi", "Daha gerisi Latince <em>mantele</em>: “el bezi, peşkir”.", "Arapçaya Yunanca ve Aramice yoluyla geçtiği düşünülüyor."),
  ("BONUS", "Elle başlayan kelime", "Latince <em>mantele</em>'nin <em>manus</em> “el” ile ilişkili olduğu düşünülür.", "Bir açıklamaya göre: el + silmek."),
  ("Cevap: A, Arapça", "<em>Mendil</em> Türkçeye Arapça <em>mindīl</em>'den geldi.", "Kumaş mendil mi, kâğıt mendil mi?"))
d["dosyalar"] += [
  ogle("sal", "<i>Kilit</i>'in Farsça aslı ne demekti?", [["A", "Anahtar"], ["B", "Kapı"], ["C", "Demir"]], "kilit"),
  metin("sal", "GÖÇMEN KELİMELER", "Rusçada kara taş",
        "Rusça <em>karandaş</em>: kurşun kalem.<br>Kökü: <em>kara taş</em>.",
        "Kelime Türk dillerinden Rusçaya geçti; Tatarcada kara taş “grafit” demek. Rusçada 16.–17. yüzyıldan beri kayıtlı."),
  gece("sal", "<i>Mendil</i>'in Latince atası ne demekti?", [["A", "El bezi"], ["B", "Mektup"], ["C", "Şal"]], "A", "Mendilin")]
G["sal"] = d
# CAR kilit
d = sabah("car", "047", "kilit", "isim · kapama aracı", "kilīd", "FARSÇA",
  "Kapıyı kapatan kelime, aslında onu açan şeyin adıydı.",
  ("KÖKÜ", "Farsçadan", "Farsça <em>kilīd</em>: “<em>anahtar</em>”.", "Evet: kilidin Farsça aslı anahtar demek."),
  ("YUNANCA", "Daha eski bir anahtar", "Farsçaya Eski Yunanca <em>kleís</em> “anahtar”tan geçtiği düşünülüyor.", "Yunanca kleíō: “kapatmak”."),
  ("TÜRKÇEDE", "Yeni bir aile", "Türkçe eklerle büyüdü: <em>kilitlemek, kilitli, asma kilit</em>.", "Kelime alındıktan sonra Türkçenin malı oldu."),
  ("Cevap: A, anahtar", "<em>Kilit</em>'in Farsça aslı <em>kilīd</em>: “anahtar”.", "Anahtarınızı en son nerede kaybettiniz?"))
d["dosyalar"] += [
  ogle("car", "<i>Kutlamak</i>'taki <i>kut</i> ne demek?", [["A", "Baht, mutluluk"], ["B", "Toplanmak"], ["C", "Bağırmak"]], "kut"),
  {"tip": "story", "ad": "car_ogle_hikaye_2", "etiket": "SİZİN ORALARDA NASIL DENİR?",
   "soru": "Ayçiçeği çekirdeğine sizin oralarda ne denir?", "kelime": '<span style="font-size:170px">çekirdek?</span>',
   "alt": "Akşam 19:30 gönderisine memleketinle yaz.<br>Cevapları pazartesi adınla paylaşıyoruz."},
  {"tip": "metin", "ad": "car_aksam", "etiket": "SİZİN ORALARDA NASIL DENİR?", "sayfa": "", "baslik": "Çekirdek mi, çiğdem mi?",
   "metin": "Ayçiçeği çekirdeğine<br>sizin oralarda <em>ne denir</em>?",
   "not": "Memleketinle birlikte yorumlara yaz; cevapları pazartesi hikâyede adınla paylaşıyoruz.", "sag": "YORUMA YAZ ↓"},
  gece("car", "<i>Kilit</i>'in Farsça aslı ne demek?", [["A", "Kapı"], ["B", "Anahtar"], ["C", "Demir"]], "B", "Kilidin")]
G["car"] = d
# PER kut
d = sabah("per", "048", "kut", "isim · baht, uğur", "ḳut", "ESKİ TÜRKÇE",
  "Bu gece herkes birbirini kutlayacak; kökünde bu kelime var.",
  ("KÖKÜ", "Baht, mutluluk", "Eski Türkçe <em>kut</em>: “baht, tanrısal lütuf, mutluluk”.", "Orhun Yazıtları'nda (8. yüzyıl) geçiyor."),
  ("AİLE", "Kutlu, kutsal…", "<em>kutlu</em>: bahtı açık<br><em>kutsal, kutlamak</em>", "Sözlükler bu kelimeleri kut ile ilişkilendirir."),
  ("KAŞGARLI", "Bin yıl önce de", "<em>Divanü Lügati't-Türk</em> (1073) de kut'u “şans, talih” diye anar.", "Kut, eski Türk devlet anlayışında da önemli bir kavramdı."),
  ("Cevap: A, baht", "<em>Kut</em>, Eski Türkçede “baht, mutluluk” demek.", "Yeni yılınız kutlu olsun!"))
d["dosyalar"] += [
  ogle("per", "<i>Makarna</i>'nın adı hangi ülkeden yola çıktı?", [["A", "Çin"], ["B", "İtalya"], ["C", "Yunanistan"]], kucuk("makarna", 190)),
  metin("per", "DEYİMİN ASLI", "Pabucu dama atılmak", "Anlamı: <em>gözden düşmek</em>, ikinci plana itilmek.",
        "Esnaf teşkilatında kötü iş çıkaranın ayakkabısının dama atıldığı anlatılır; ayrıntılar kaynağa göre değişir."),
  gece("per", "<i>Kut</i> Eski Türkçede ne demek?", [["A", "Baht, mutluluk"], ["B", "Toplantı"], ["C", "Kale"]], "A", "Kutun")]
G["per"] = d
# CUM makarna
d = sabah("cum", "049", "makarna", "isim · hamur işi" + SM % 210, "maccheroni", "İTALYANCA",
  "Yılın ilk günü, en tanıdık tabaklardan biri; adı güney İtalya'dan.",
  ("KÖKÜ", "Güney İtalya'dan", "İtalyanca <em>maccheroni</em>, Sicilyaca <em>maccarruna</em>.", "İlk biçimleri 14. yüzyılda güney İtalya ağızlarında görülür."),
  ("YOLCULUK", "Rumca üzerinden", "Türkçeye Rumca <em>makarónia</em> yoluyla geçtiği belirtilir.", "Kaynaklar bu yolda tam birleşmiyor."),
  ("BONUS", "Kökü hâlâ belirsiz", "İtalyanca kelimenin nereden geldiği <em>kesin değil</em>.", "Arapça kökenli olabileceğini öne sürenler de var."),
  ("Cevap: B, İtalya", "<em>Makarna</em>'nın adı İtalyanca <em>maccheroni</em>'den.", "Makarnayı en çok nasıl seversiniz?"))
d["dosyalar"] += [
  ogle("cum", "<i>Çarşaf</i>'ın Farsça aslı ne demek?", [["A", "Gece örtüsü"], ["B", "Dört köşe"], ["C", "Beyaz bez"]], "çarşaf"),
  metin("cum", "AYNI KÖKTEN", "Tek kök: ş-r-b", "<em>şerbet, şarap,<br>şurup, meşrubat</em>",
        "Arapça ş-r-b kökü “içmek”. Hepsi içilen bir şeyin adı."),
  gece("cum", "<i>Makarna</i> Türkçeye hangi dil yoluyla geçti?", [["A", "Rumca"], ["B", "Fransızca"], ["C", "Arapça"]], "A", "Makarnanın")]
G["cum"] = d
# CMT çarşaf
d = sabah("cmt", "050", "çarşaf", "isim · yatak örtüsü<style>.tur{margin-top:44px}</style>", "çâder-şeb", "FARSÇA",
  "Her gece üstünde uyuyoruz; adı da geceden geliyor.",
  ("KÖKÜ", "Gece örtüsü", "Farsça <em>çâder</em> “örtü” + <em>şeb</em> “gece”.", "Çâder-şeb zamanla çarşaf'a dönüştü."),
  ("İKİ ANLAM", "Yataktan sokağa", "Önce yatak ya da yorgan örtüsüydü; sonra bir <em>dış giysinin</em> de adı oldu.", "Giysi olarak çarşaf, Tanzimat döneminde yaygınlaştı."),
  ("BONUS", "Şeb-i Arûs", "<em>Şeb</em>, Şeb-i Arûs'taki “gece”.", "Şeb-i Arûs: “düğün gecesi”."),
  ("Cevap: A, gece örtüsü", "<em>Çarşaf</em>, Farsça <em>çâder-şeb</em> “gece örtüsü”nden.", "Çarşaf değiştirme günü hangi gün?"))
d["dosyalar"] += [
  ogle("cmt", "<i>Patlıcan</i>'ın adının en eski izi nerede?", [["A", "Hindistan"], ["B", "Mısır"], ["C", "Anadolu"]], kucuk("patlıcan", 190)),
  {"tip": "soru", "ad": "cmt_aksam", "etiket": "HAFTANIN BÜYÜK QUIZ'İ", "sayfa": "", "baslik": "Türkçeden dünyaya",
   "metin": "Bu haftanın Reels kelimelerinden hangisi Türkçeden yola çıktı?", "secenekler": [["A", "bere"], ["B", "dümen"], ["C", "bergamot"], ["D", "kahkaha"]]},
  gece("cmt", "<i>Çarşaf</i>'taki <i>şeb</i> ne demek?", [["A", "Gece"], ["B", "Beyaz"], ["C", "Yatak"]], "A", "Çarşafın")]
G["cmt"] = d
# PAZ patlıcan
d = sabah("paz", "051", "patlıcan", "isim · sebze<style>.tur{margin-top:44px}</style>" + SM % 200, "bādingān", "FARSÇA",
  "Mutfağımızın en sevilen sebzelerinden; adı Hindistan'dan yola çıktı.",
  ("KÖKÜ", "Farsça, Arapça", "Farsça <em>bādingān</em>, Arapça <em>bādincān</em>.", "Türkçeye Arapça yoluyla geldiği de belirtilir."),
  ("HİNDİSTAN", "Daha gerisi Sanskritçe", "Sanskritçe <em>vātiṅgaṇa</em>'ya dayanır.", "Bitki de Hint kökenli."),
  ("TÜRKÇEDE", "700 yıllık kayıt", "Türkçede ilk kayıt <em>Codex Cumanicus</em>, 1303.", "Kumanca bir sözlük-derleme."),
  ("Cevap: A, Hindistan", "<em>Patlıcan</em>'ın adının izi Sanskritçeye gidiyor.", "Yarın yeni hafta, yeni kelimeler. Takipte kal."))
d["dosyalar"] += [
  ogle("paz", "<i>Perde</i> Türkçeye hangi dilden geldi?", [["A", "Farsça"], ["B", "Arapça"], ["C", "Rumca"]], "perde",
       alt="Cevap pazartesi sabahı, yeni gönderide."),
  {"tip": "metin", "ad": "paz_aksam", "etiket": "HAFTANIN ÖZETİ", "sayfa": "28 ARALIK – 3 OCAK", "baslik": "Bu haftanın 14 kelimesi",
   "metin": "<div style=\"display:grid;grid-template-columns:1fr 1fr;column-gap:40px;font-size:34px;line-height:1.55\"><div><em>nar</em> Farsça<br><em>mendil</em> Arapça<br><em>kilit</em> Farsça<br><em>kut</em> Eski Türkçe<br><em>makarna</em> İtalyanca<br><em>çarşaf</em> Farsça<br><em>patlıcan</em> Farsça</div><div><em>şerbet</em> Arapça<br><em>simit</em> Arapça<br><em>kahkaha</em> Arapça<br><em>bergamot</em> Türkçe<br><em>bere</em> Fransızca<br><em>dümen</em> Venedikçe<br><em>lamba</em> Yunanca</div></div>",
   "not": "Hangisi seni en çok şaşırttı?", "sag": "KAYDET ✦"},
  gece("paz", "<i>Patlıcan</i>'ın Türkçedeki ilk kaydı hangi eserde?", [["A", "Codex Cumanicus"], ["B", "Kutadgu Bilig"], ["C", "Dede Korkut"]], "A", "Patlıcanın")]
G["paz"] = d
for k, v in G.items():
    json.dump(v, open(os.path.join(D, k + ".json"), "w"), ensure_ascii=False, indent=1)
print("ok")
