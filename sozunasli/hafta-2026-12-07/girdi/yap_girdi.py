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
# PZT ıspanak
d = sabah("pzt", "024", "ıspanak", "isim · yeşil yapraklı sebze" + SM % 210, "ispanāḫ", "FARSÇA",
  "Adı İspanya'yı çağrıştırıyor, ama yolu başka yerden geçiyor.",
  ("KÖKÜ", "Farsçadan", "Farsça <em>ispanāḫ</em>; daha gerisi Orta Farsça <em>*spanāg</em>.", "Arapçaya isfanāj olarak, oradan Avrupa dillerine geçti."),
  ("YANLIŞ İZ", "İspanya ile ilgisi yok", "“İspanyol otu” yorumu bir <em>halk etimolojisi</em>.", "İspanyolca espinaca da Arapça üzerinden aynı Farsça kelimeden."),
  ("ESKİ KAYIT", "Yaklaşık 1300'den", "Kıpçakça <em>Codex Cumanicus</em>'ta “ispanak” biçimiyle geçer.", "Bu hafta: Aztekçeden Macarcaya yedi yolculuk."),
  ("Cevap: B, Farsça", "<em>Ispanak</em>, Farsça <em>ispanāḫ</em>'tan geliyor; İspanya'dan değil.", "Sizce ıspanak mı, pazı mı?"))
d["dosyalar"] += [
  ogle("pzt", "<i>Pantolon</i> adını nereden alıyor?", [["A", "Bir tiyatro karakterinden"], ["B", "Bir şehirden"], ["C", "Bir kumaştan"]], "pantolon"),
  {"tip": "soru", "ad": "pzt_aksam", "etiket": "HANGİSİ TÜRKÇE?", "sayfa": "", "baslik": "Yalnızca biri Türkçe",
   "metin": "Üçü de sofrada. Hangisi aslen Türkçe?", "secenekler": [["A", "tabak"], ["B", "kase"], ["C", "çatal"]]},
  gece("pzt", "<i>Ispanak</i> adını İspanya'dan mı alıyor?", [["A", "Evet, oradan"], ["B", "Hayır, Farsçadan"], ["C", "Hayır, Latinceden"]], "B", "Ispanağın")]
G["pzt"] = d
# SAL pantolon
d = sabah("sal", "025", "pantolon", "isim · giysi" + SM % 200, "pantalon", "FRANSIZCA",
  "Her gün giydiğimiz bu giysinin adı, bir sahne karakterinden.",
  ("KÖKÜ", "Fransızcadan", "Türkçeye Fransızca <em>pantalon</em>'dan geçti.", "Osmanlıcada pantalon ve pantolon diye iki yazımı var."),
  ("SAHNE", "Pantalone", "İtalyan halk tiyatrosunda <em>Pantalone</em>: yaşlı, cimri bir Venedikli tüccar.", "Dar, uzun pantolonuyla tanınırdı; giysi onun adını aldı."),
  ("BONUS", "İngilizce pants", "İngilizce <em>pants</em> da <em>pantaloons</em>'un kısalmışı.", "Adın bir azizden geldiği söylenir; bu kesin değil."),
  ("Cevap: A, bir karakterden", "<em>Pantolon</em>, sahnedeki <em>Pantalone</em>'nin giysisinden.", "Adını bir kişiden alan başka eşya biliyor musunuz?"))
d["dosyalar"] += [
  ogle("sal", "<i>Kumbara</i> Osmanlıcada başka neydi?", [["A", "Bomba"], ["B", "Kese"], ["C", "Sandık"]], "kumbara"),
  metin("sal", "GÖÇMEN KELİMELER", "Türkçeden dünyaya",
        "<em>dolma</em> ⟶ <i>dolmás</i> (Yunanca)<br><em>kalpak</em> ⟶ <i>colback</i> (Fransızca)<br><em>sucuk</em> ⟶ <i>sudžuk</i> (Bulgarca, Sırpça)",
        "Üçü de Osmanlı Türkçesinden komşu dillere geçti; kalpak Fransızcada bir asker başlığının adı oldu."),
  gece("sal", "<i>Pantalone</i> kimdi?", [["A", "Bir sahne karakteri"], ["B", "Fransız bir terzi"], ["C", "Bir İtalyan kral"]], "A", "Pantolonun")]
G["sal"] = d
# ÇAR kumbara
d = sabah("car", "026", "kumbara", "isim · para biriktirme kutusu" + SM % 210, "ḫumbāre", "FARSÇA",
  "Bozuk paraların evi; adının bir de patlayıcı geçmişi var.",
  ("KÖKÜ", "Küçük küp", "Farsça <em>ḫumbāre</em>: <em>ḫum</em> “küp” kelimesinin küçültmesi.", None),
  ("İKİ ANLAM", "Kumbara ve humbara", "Osmanlıcada <em>humbara</em> barut doldurulmuş demir mermi demekti.", "Para kutusu anlamı da 1500'lerden beri kayıtlı."),
  ("ORDUDA", "Humbaracılar", "Osmanlı ordusunda humbara atan askerlere <em>humbaracı</em> denirdi.", "Humbaracı Ocağı 1733'te Avrupa usulüne göre yeniden düzenlendi."),
  ("Cevap: A, bomba", "<em>Humbara</em> bir mermiydi; <em>kumbara</em> içi doldurulan küçük küp.", "Çocukken kumbaranız var mıydı?"))
d["dosyalar"] += [
  ogle("car", "<i>Soba</i> Türkçeye hangi dilden geldi?", [["A", "Rusça"], ["B", "Macarca"], ["C", "Almanca"]], "soba"),
  metin("car", "YANLIŞ BİLİNENLER", "Yalnış mı, yanlız mı?",
        "Doğrusu <em>yanlış</em>: kökü yanılmak.<br>Doğrusu <em>yalnız</em>: Eski Türkçe yalıŋ'dan.",
        "Kökü hatırlayınca yazım kolaylaşıyor: yanıl-mak ⟶ yanlış, yalın ⟶ yalnız."),
  gece("car", "<i>Kumbara</i>'nın Farsça aslı ne demek?", [["A", "Küçük küp"], ["B", "Para kesesi"], ["C", "Demir kutu"]], "A", "Kumbaranın")]
G["car"] = d
# PER soba
d = sabah("per", "027", "soba", "isim · ısıtma aracı", "szoba", "MACARCA",
  "Kışın ısındığımız bu aracın adı, Macarcada bir odayı anlatıyor.",
  ("KÖKÜ", "Macarcadan", "Macarca <em>szoba</em>: önce “ocaklı oda”, bugün yalnızca <em>oda</em>.", "Türkçedeki ilk kayıtlarından biri Evliya Çelebi'de."),
  ("DAHA GERİSİ", "Almanca Stube", "Macarca kelime Eski Yüksek Almanca <em>stuba</em>'dan: “ısıtılan oda”.", "Bugünkü Almanca Stube de aynı kelime."),
  ("KOMŞULARDA", "Sırpçada da oda", "Sırpça, Hırvatça ve Slovencede <em>soba</em> hâlâ “oda” demek.", "Biz odayı değil, onu ısıtan aracı aldık."),
  ("Cevap: B, Macarca", "<em>Soba</em>, Macarca <em>szoba</em>'dan; daha gerisi Almanca.", "Sizin evde soba var mı, vardı mı?"))
d["dosyalar"] += [
  ogle("per", "<i>Çikolata</i>'nın kökü hangi dilde?", [["A", "İspanyolca"], ["B", "Aztekçe"], ["C", "İtalyanca"]], "çikolata"),
  metin("per", "DEYİMİN ASLI", "Pabucu dama atılmak", "Anlamı: <em>gözden düşmek</em>, değerini yitirmek.",
        "Rivayete göre esnaf loncalarında çürük mal yapan ayakkabıcının pabucu dama atılırmış."),
  gece("per", "Macarca <i>szoba</i> bugün ne demek?", [["A", "Oda"], ["B", "Ateş"], ["C", "Duman"]], "A", "Sobanın")]
G["per"] = d
# CUM çikolata
d = sabah("cum", "028", "çikolata", "isim · kakao ürünü" + SM % 200, "xocolatl", "NAHUATL",
  "Okyanus aşıp gelen bu tatlının adı, Aztek dilinden.",
  ("KÖKÜ", "Aztekçeden", "Nahuatl (Aztek dili) <em>xocolatl</em>; çoğu kaynak “acı su” diye açıklar.", "Bu açıklama yaygın ama kesin değil."),
  ("YOLCULUK", "Okyanusun öte yakası", "Önce İspanyolca <em>chocolate</em>, sonra İtalyanca <em>cioccolata</em>.", "Türkçeye İtalyancadan geçti."),
  ("ESKİ KAYIT", "1792'den beri", "Türkçede ilk kayıtlarından biri bir Viyana elçisinin sefaretnamesinde.", "Aztekler içeceği soğuk, İspanyollar sıcak içerdi."),
  ("Cevap: B, Aztekçe", "<em>Çikolata</em>'nın kökü Nahuatl dilindeki <em>xocolatl</em>.", "Sütlü mü, bitter mi?"))
d["dosyalar"] += [
  ogle("cum", "<i>Salep</i>'in adında hangi hayvan saklı?", [["A", "Tilki"], ["B", "Keçi"], ["C", "Kuş"]], "salep"),
  metin("cum", "AYNI KÖKTEN", "Tek kök: s-l-m", "<em>selam, selamet, teslim,<br>İslam, Müslüman, silm</em>",
        "Arapça s-l-m kökü “esenlik, barış, teslim olma” fikrini taşır. İbranice shalom da aynı Sami köktendir."),
  gece("cum", "<i>Çikolata</i> Türkçeye hangi dil yoluyla geldi?", [["A", "İtalyanca"], ["B", "Arapça"], ["C", "Rusça"]], "A", "Çikolatanın")]
G["cum"] = d
# CMT salep
d = sabah("cmt", "029", "salep", "isim · kış içeceği", "ṯaʿlab", "ARAPÇA",
  "Kış akşamlarının sıcak içeceği, adını bir hayvandan alıyor.",
  ("KÖKÜ", "Tilki", "Arapça <em>ṯaʿlab</em>: “tilki”.", "Uzun bir bitki adının kısalmış hâli."),
  ("BİTKİ", "Orkide yumrusu", "Salep, bir <em>orkide</em> türünün yumrusundan elde edilen toz.", "Arapçada bitkinin adı “tilki yumrusu” gibi bir benzetmeydi."),
  ("BONUS", "İngilizcede de salep", "İngilizce <em>salep</em> Türkçeden alındı.", "Türkçede ilk kayıtlarından biri Evliya Çelebi'de."),
  ("Cevap: A, tilki", "<em>Salep</em>, Arapça <em>ṯaʿlab</em> “tilki”den geliyor.", "Salep mi, boza mı?"))
d["dosyalar"] += [
  ogle("cmt", "<i>Poyraz</i> Türkçeye hangi dilden geldi?", [["A", "Yunanca"], ["B", "Arapça"], ["C", "Eski Türkçe"]], "poyraz"),
  {"tip": "soru", "ad": "cmt_aksam", "etiket": "HAFTANIN BÜYÜK QUIZ'İ", "sayfa": "", "baslik": "Biri öz Türkçe",
   "metin": "Bu haftanın kelimelerinden hangisi?", "secenekler": [["A", "soba"], ["B", "yelek"], ["C", "kumbara"], ["D", "palto"]]},
  gece("cmt", "<i>Salep</i> hangi bitkiden elde edilir?", [["A", "Orkide"], ["B", "Lale"], ["C", "Gül"]], "A", "Salebin")]
G["cmt"] = d
# PAZ poyraz
d = sabah("paz", "030", "poyraz", "isim · kuzeyden esen rüzgâr" + SM % 185, "boréas", "YUNANCA",
  "Kışın kapıyı çarpan rüzgârın adı, bir mitoloji tanrısından.",
  ("KÖKÜ", "Kuzey rüzgârı", "Yunanca <em>boréas</em>: “kuzey rüzgârı”.", "Rumca söylenişi voreas; p sesinin nasıl geldiği tam açık değil."),
  ("MİTOLOJİ", "Rüzgâr tanrısı", "Yunan mitolojisinde <em>Boreas</em>, kuzey rüzgârının tanrısı.", None),
  ("ESKİ KAYIT", "Önce “foryaz”", "Eski metinlerde <em>foryaz</em> biçimiyle geçer.", "Lodos da Yunancadan: nótos “güney rüzgârı”."),
  ("Cevap: A, Yunanca", "<em>Poyraz</em>, Yunanca <em>boréas</em>'tan geliyor.", "Yarın yeni hafta, yeni kelimeler. Takipte kal."))
d["dosyalar"] += [
  ogle("paz", "<i>Tebeşir</i> Türkçeye hangi dilden geldi?", [["A", "Fransızca"], ["B", "Farsça"], ["C", "Yunanca"]], "tebeşir",
       alt="Cevap pazartesi sabahı, yeni gönderide."),
  {"tip": "metin", "ad": "paz_aksam", "etiket": "HAFTANIN ÖZETİ", "sayfa": "7 – 13 ARALIK", "baslik": "Bu haftanın 14 kelimesi",
   "metin": "<div style=\"display:grid;grid-template-columns:1fr 1fr;column-gap:40px;font-size:36px;line-height:1.55\"><div><em>ıspanak</em> Farsça<br><em>pantolon</em> Fransızca<br><em>kumbara</em> Farsça<br><em>soba</em> Macarca<br><em>çikolata</em> Nahuatl<br><em>salep</em> Arapça<br><em>poyraz</em> Yunanca</div><div><em>patates</em> Taíno<br><em>yelek</em> Türkçe<br><em>hamam</em> Arapça<br><em>palto</em> Fransızca<br><em>çorap</em> Arapça<br><em>lodos</em> Yunanca<br><em>Noel</em> Latince</div></div>",
   "not": "Hangisi seni en çok şaşırttı?", "sag": "KAYDET ✦"},
  gece("paz", "Yunanca <i>Boreas</i> hangi rüzgâr?", [["A", "Kuzey rüzgârı"], ["B", "Güney rüzgârı"], ["C", "Batı rüzgârı"]], "A", "Poyrazın")]
G["paz"] = d
for k, v in G.items():
    json.dump(v, open(os.path.join(D, k + ".json"), "w"), ensure_ascii=False, indent=1)
print("ok")
