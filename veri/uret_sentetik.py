#!/usr/bin/env python3
"""
2. koşu tipi (Maiden · 2 yaşlı İngilizler · 1200 m · Kum) için SENTETİK yarış verisi üretir.

Gerçek yarış verisi DEĞİLDİR: atlar, jokey/antrenör kombinasyonları, formlar, oranlar ve
sonuçlar rastgele üretilmiştir. Eğitim/test amaçlıdır; bahis tahmini için kullanılamaz.

Kullanım:  python3 uret_sentetik.py [yarış_sayısı] [seed]
Çıktılar (bu dosyanın yanına):
  sentetik-2kosu.json        tüm yarışlar (atlar + simüle sonuç)
  sentetik-2kosu.csv         at bazında düz tablo
  sentetik-2kosu-ornek.txt   ilk 12 yarış, TJK metin formatında (uygulamanın "yapıştır" alanına girer)
"""
import csv, json, math, random, sys, os

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
rnd = random.Random(SEED)
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- havuzlar (örnek bültendeki isimlerden esinli) ----
JOKEYLER = ["A.ÇELİK","MÜS.ÇELİK","SAL.ÇELİK","V.ABİŞ","M.AKYAVUZ","Ö.YILDIRIM","M.G.ARSLAN","M.A.AKGÖBEK",
            "M.A.SOLMAZ","B.KILINÇ","K.C.ABİŞ","M.KESKİN","M.UYAR","R.KURT","SERH.ÇELİK","T.BALİ","M.T.COŞKUN",
            "Ö.ORDU","M.ÖZDEMİR","İ.AKIN","D.KONUK","M.AKDAĞ","M.BAYIR","H.KARATAŞ","E.YILMAZ","O.ŞAHİN"]
ANTRENORLER = ["A.ÇİFTÇİ","A.İPEK","M.ÖZYİĞİT","S.ALTUNDAĞ","U.ÇİÇEK","Z.YILMAZ","V.TEKİN","K.ARDA","H.SUNKAR",
               "HAS.YILDIRIM","E.ACER","E.YEŞİL","İS.TEKİNALP","HÜS.TEKİNALP","Y.TUNCAY","M.ARSLAN","S.KAN","B.DEMİRKAPU",
               "R.TAŞDELEN","S.GÜRKAN","C.KATI","E.PUL","İ.KÖROĞLU","U.KULAK"]
SAHIPLER = ["ANZİLHA ALADAĞ","AKIN ÖZTÜRK","YILMAZ BOZKUŞ","FERHAT YETİŞ","AYSEL DOĞAN","CEM KAAN PARSAK","AHMET BARMAN",
            "ZELİHA ŞAHİN","SERDAL ADALI","SEMİH KATI","ALİ RIZA KÖSEALİ","R.İLAYDA KAŞDAN","İSHAK ŞAHİN","ANTONINA BİLGİN",
            "ŞEBNEM YÜCE","YASEMİN ADALI","MURAT KAHRAMAN","HASAN ASLANDAĞ","HALİT DEMİRKAPU","MAHMUT KARAKEÇİ"]
BABALAR = ["AKGÜN","KLIMT (USA)","KLUGER (JPN)","NOBEL PRIZE (IRE)","RUN AWAY AND HIDE (USA)","SPARTACUS* (IRE)",
           "FEARLESS KING (GB)","SIOUX NATION (USA)","ELARQAM (GB)","BODEMEISTER (USA)","MARCAVELLY (USA)","SATONO ARES (JPN)",
           "GOKEN (FR)","WAR CORRESPONDENT (USA)","TOROK (IRE)","VICTOIRE PISA (JPN)","MYBOYCHARLIE (IRE)","KANEKO",
           "THREE VALLEYS (USA)","TOUGH GUY","LUXOR","CATAPULT (USA)","BATTLEGROUND (USA)","PAPA CLEM (USA)"]
ANNELER = ["ÖZEL","JULE OF SUCCESS (USA)","RIVER CREME","STROLL ON (IRE)","GRIZABELLA","BOUJEE","STRIKE FORCE",
           "PRINCESS FATIMA (IRE)","MARIA NOVELLA (IRE)","ROYAL CHICK","COCONUT","AMAZON QUEEN","ZALASULTAN","KEEP YOUR SMILE",
           "PELEKAI (GB)","MELEKÖZGE","DELUX CAT","GÜNEŞKIZ","SPECTACULAR SWORD","STAR KIZ","OLINDA","LADY NINJA"]
ANNE_BABASI = ["INVINCIBLE SON (IRE)","SUCCESSFUL APPEAL (USA)","PAN RIVER","EXCEED AND EXCEL (AUS)","DEHERE (USA)",
               "MARCAVELLY (USA)","STRIKE THE GOLD (USA)","ORATORIO (IRE)","CARAVAGGIO (USA)","KANEKO","UNACCOUNTED FOR (USA)",
               "PLEASANTLY PERFECT (USA)","MOUNTAIN CAT (USA)","BUSHRANGER (IRE)","LION HEART (USA)","KODIAC (GB)","WIN RIVER WIN (USA)"]
ON = ["KING","LORD","BLUE","GOLD","SILENT","DARK","STAR","RED","WILD","FAST","ROYAL","SUPER","BORSACI","ANADOLU","KARA","BEYAZ",
      "TOROS","EGE","GECE","RÜZGAR","MAVİ","ALTIN","KAYRA","TUNA","DOĞAN","YILDIZ","ŞİMŞEK","FIRTINA","KARTAL","ASLAN"]
ARKA = ["SERGEN","STORM","DEEP","QUEEN","MAN","HAN","BABA","FACE","GIRL","SYMPHONY","INVENTION","ZAFER","BEY","PRENS","KIZ",
        "OĞLU","RÜYASI","HAKAN","SPARTACUS","LEGEND","WARRIOR","DREAM","SPIRIT","SHADOW","FIRE","WIND","POWER","BB","X","TUĞRA"]
EKIPMAN = ["", "K", "KG", "DB", "SK", "SKG", "KG K", "KG SK", "K DB", "DB SK", "KG DB SK", "KG K DB", "DB SKG SK", "SKG SK"]
ZEMIN = ["Nemli","İyi","Normal","Ağır","Yumuşak"]
HAVA = ["12 C , AÇIK , NEM %60","9 C , PARÇALI BULUTLU , NEM %72","15 C , AÇIK , NEM %48","7 C , HAFİF YAĞMURLU , NEM %88",
        "11 C , BULUTLU , NEM %70","18 C , AÇIK , NEM %40"]

def ad_uret(kullanilan):
    while True:
        a = f"{rnd.choice(ON)} {rnd.choice(ARKA)}"
        if rnd.random() < 0.12: a += f" {rnd.choice(['II','JR','BB'])}"
        if a not in kullanilan:
            kullanilan.add(a); return a

def tr(x, nd=2):
    return f"{x:.{nd}f}".replace(".", ",")

def yarisi_uret(idx):
    n = rnd.choices(range(6, 13), weights=[2, 5, 8, 8, 6, 4, 2])[0]
    kul = set()
    yetenek = [rnd.gauss(0, 1) for _ in range(n)]
    kulvar = list(range(1, n + 1)); rnd.shuffle(kulvar)
    atlar = []
    for i in range(n):
        ilk_cikis = rnd.random() < 0.22            # hiç koşmamış
        k = 0 if ilk_cikis else rnd.choices([1, 2, 3, 4, 5, 6], weights=[8, 10, 8, 6, 3, 2])[0]
        # form: yetenekle ilişkili, maiden olduğu için 1 (galibiyet) yok; 0 = 10. ve geri
        digs = []
        for _ in range(k):
            beklenen = 5.2 - 1.6 * yetenek[i] + rnd.gauss(0, 1.8)
            d = int(round(beklenen)); d = max(2, min(10, d))
            digs.append(0 if d >= 10 else d)
        form = "".join(map(str, digs))             # soldaki en yeni (uygulamadaki varsayım)
        kgs = "" if ilk_cikis else rnd.choice([rnd.randint(7, 14), rnd.randint(14, 35), rnd.randint(14, 35), rnd.randint(36, 80), rnd.randint(81, 240)])
        hp = "" if ilk_cikis else max(14, min(34, int(round(22 + 3.2 * yetenek[i] + rnd.gauss(0, 3)))))
        en_iyi = ""
        if not ilk_cikis and rnd.random() < 0.7:
            sn = 78.5 - 1.1 * yetenek[i] + rnd.gauss(0, 0.9) - 60
            en_iyi = f"1.{int(sn):02d}.{rnd.randint(0,99):02d}"
        kilo = rnd.choice([57, 57, 57, 60, 60, 53, 55])
        ekstra = rnd.choice(["", "", "", "+0.10", "+0.30", "+0.70", "+2.00"])
        kosmaz = rnd.random() < 0.03
        atlar.append(dict(
            no=i + 1, ad=ad_uret(kul), yas=2, cinsiyet=rnd.choice(["e", "e", "e", "d"]),
            baba=rnd.choice(BABALAR), anne=rnd.choice(ANNELER), anne_babasi=rnd.choice(ANNE_BABASI),
            kilo_ham=f"{kilo}{ekstra}", kilo=round(kilo + (float(ekstra[1:]) if ekstra else 0), 1),
            jokey=rnd.choice(JOKEYLER), cirak=rnd.random() < 0.18, sahip=rnd.choice(SAHIPLER),
            antrenor=rnd.choice(ANTRENORLER), kulvar=kulvar[i], st=rnd.randint(1, n), hp=hp,
            form=form, kgs=kgs, s20=rnd.randint(10, 20), en_iyi=en_iyi, ekipman=rnd.choice(EKIPMAN),
            kosmaz=kosmaz, _yetenek=yetenek[i]))
    kosan = [a for a in atlar if not a["kosmaz"]]
    # piyasa: yeteneğin gürültülü bir okuması; iade ~%80
    ham = [math.exp(0.95 * (a["_yetenek"] + rnd.gauss(0, 0.45))) for a in kosan]
    tot = sum(ham)
    for a, h in zip(kosan, ham):
        p = h / tot
        a["agf"] = round(p * 100)
        a["oran"] = max(1.1, round(0.8 / max(p, 0.01), 2))
    for a in atlar:
        if a["kosmaz"]: a["agf"] = 0; a["oran"] = None
    sirala = sorted(kosan, key=lambda a: -a["agf"])
    for r, a in enumerate(sirala, 1): a["agf_sira"] = r
    # sonuç: Plackett-Luce, gerçek yetenek + gürültü
    guc = {a["no"]: math.exp(1.0 * a["_yetenek"] + rnd.gauss(0, 0.6)) for a in kosan}
    kalan = list(guc); sonuc = []
    while kalan:
        t = sum(guc[k] for k in kalan); x = rnd.random() * t; c = 0
        for k in kalan:
            c += guc[k]
            if x <= c: sonuc.append(k); kalan.remove(k); break
    for r, no in enumerate(sonuc, 1):
        next(a for a in atlar if a["no"] == no)["sonuc"] = r
    for a in atlar:
        a.setdefault("sonuc", None); a.pop("_yetenek")
    return dict(
        id=f"SENT-2K-{idx:05d}", sentetik=True, kosu_no=2, saat=rnd.choice(["14.30","15.00","15.30","16.00","17.30"]),
        tur="Maiden", yas_grubu="2 Yaşlı İngilizler", sikle_sart="57 kg", mesafe=1200, pist="Kum",
        zemin=rnd.choice(ZEMIN), hava=rnd.choice(HAVA), ikramiye_1=545000, eid="1.12.20",
        at_sayisi=len(kosan), atlar=atlar, kazanan_no=sonuc[0] if sonuc else None)

def tjk_metni(y):
    L = [f"2. Koşu {y['saat']} Maiden , {y['yas_grubu']}, {y['sikle_sart']}, {y['mesafe']} {y['pist']} , E.İ.D. : {y['eid']}",
         "N\tAt İsmi\tYaş\tOrijin(Baba - Anne)\tSıklet\tJokey\tSahip\tAntrenör\tSt\tHP\tSon 6 Y.\tKGS\ts20\tEn İyi D.\tGny\tAGF\tİdm"]
    for a in y["atlar"]:
        ad = f"{a['ad']} ({a['kulvar']}) {a['ekipman']}".rstrip() + " "
        if a["kosmaz"]: ad = f"{a['ad']} {a['ekipman']} (Koşmaz) ".replace("  ", " ")
        ori = f"{a['baba']}- {a['anne']} / {a['anne_babasi']}"
        jok = a["jokey"] + (" AP " if a["cirak"] else "")
        gny = "-" if a["oran"] is None else tr(a["oran"])
        agf = f"%{a['agf']}({a.get('agf_sira', 10)})"
        satir = "\t".join([str(a["no"]), ad, f"2y d {a['cinsiyet']}", ori, a["kilo_ham"] + " ", jok, a["sahip"], a["antrenor"],
                           str(a["st"]), str(a["hp"]), a["form"][::-1], str(a["kgs"]), str(a["s20"]), a["en_iyi"]])
        if a["en_iyi"]:
            L.append(satir); L.append(f"{gny}\t{agf}\t ")
        else:
            L.append(satir + f"\t{gny}\t{agf}\t ")
    return "\n".join(L)

yarislar = [yarisi_uret(i + 1) for i in range(N)]

with open(os.path.join(HERE, "sentetik-2kosu.json"), "w", encoding="utf-8") as f:
    json.dump({"uyari": "SENTETİK veri — gerçek yarış değildir.", "seed": SEED, "yarislar": yarislar}, f, ensure_ascii=False)

with open(os.path.join(HERE, "sentetik-2kosu.csv"), "w", encoding="utf-8", newline="") as f:
    cols = ["yaris_id","saat","mesafe","pist","zemin","at_sayisi","no","ad","yas","cinsiyet","baba","anne","kilo","jokey","cirak",
            "antrenor","kulvar","hp","form","kgs","en_iyi","ekipman","oran","agf","agf_sira","kosmaz","sonuc"]
    w = csv.writer(f); w.writerow(cols)
    for y in yarislar:
        for a in y["atlar"]:
            w.writerow([y["id"], y["saat"], y["mesafe"], y["pist"], y["zemin"], y["at_sayisi"], a["no"], a["ad"], a["yas"],
                        a["cinsiyet"], a["baba"], a["anne"], a["kilo"], a["jokey"], int(a["cirak"]), a["antrenor"], a["kulvar"],
                        a["hp"], a["form"], a["kgs"], a["en_iyi"], a["ekipman"], a["oran"], a["agf"], a.get("agf_sira", ""),
                        int(a["kosmaz"]), a["sonuc"]])

with open(os.path.join(HERE, "sentetik-2kosu-ornek.txt"), "w", encoding="utf-8") as f:
    f.write("Sentetik (15/12/2026) - Yarış Programı\nAdana (13. Y.G.)\nKum: Nemli Hava: 12 C , AÇIK , NEM %60 PDF Program\n")
    f.write("\n".join(tjk_metni(y) for y in yarislar[:12]) + "\n")

top = sum(1 for y in yarislar for a in y["atlar"] if a.get("agf_sira") == 1 and a["sonuc"] == 1)
print(f"{N} yarış, {sum(y['at_sayisi'] for y in yarislar)} at | favori kazanma oranı: %{100*top/N:.1f}")
