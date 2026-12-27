"""Public biographical examples. Cities are individual associations, not lineage origins."""

L = "https://www.larousse.fr/"
LIT = L + "encyclopedie/litterature/"
CIN = L + "archives/cinema/page/"
TUN = LIT + "Tunisie/177556"

# name, Arabic spelling, city, statement, source URL, category
ROWS = [
    ("Chabbi", "الشابي", "Tozeur", "Poet Abou el Kacem Chebbi was born in al-Châbbiyya near Tozeur.", LIT + "Abu_l-Qasim_Chabbi/172301", "history"),
    ("Memmi", "ميمي", "Tunis", "Writer Albert Memmi was born in Tunis in 1920.", L + "encyclopedie/personnage/Albert_Memmi/132661", "history"),
    ("Haddad", "الحداد", "Tunis", "Tahar Haddad was born in Tunis in 1899 and wrote on workers and women's rights.", "https://www.lesclesdumoyenorient.com/Tahar-Haddad-1899-1935.html", "history"),
    ("Ibn Khaldoun", "ابن خلدون", "Tunis", "Historian Ibn Khaldoun was born in Tunis in 1332. This is a historical appellation.", "https://www.inp2020.tn/fr/2020/01/28/medina-de-tunis/", "history"),
    ("Mzali", "مزالي", "Monastir", "Political figure Muhammad Mzali was born in Monastir in 1925 and became prime minister in 1980.", L + "encyclopedie/personnage/Muhammad_Mzali/134569", "history"),
    ("Achour", "عاشور", "Abbasiya", "Habib Achour was born in Abbasiya in 1913 and led the UGTT labor organization.", L + "encyclopedie/personnage/Habib_Achour/180454", "history"),
    ("Bouraoui", "البوراوي", "Sfax", "Writer Hédi Bouraoui was born in Sfax in 1932.", LIT + "Hedi_Bouraoui/171993", "history"),
    ("Beji", "الباجي", "Tunis", "Writer Hélé Béji was born in Tunis in 1948.", LIT + "H%C3%A9l%C3%A9_Beji/171373", "history"),
    ("Meddeb", "المدب", "Tunis", "Writer Abdelwahab Meddeb was born in Tunis in 1946 and wrote Talismano.", LIT + "Abdelwahab_Meddeb/175284", "history"),
    ("Khrayyif", "خريف", "Nefta", "Writer Bachir Khrayyif was born in Nefta in 1917.", LIT + "Khrayyif/174467", "history"),
    ("Madani", "المداني", "Tunis", "Playwright Izz al-Din al-Madani was born in Tunis in 1938.", LIT + "Madani/175029", "history"),
    ("Aziza", "عزيزة", "Tunis", "Writer Mohammed Aziza, also known as Chems Nadir, was born in Tunis in 1940.", LIT + "Mohammed_dit_Chems_Nadir_Aziza/171168", "history"),
    ("Boughedir", "بوغدير", "Hammam Lif", "Filmmaker Ferid Boughedir was born in Hammam Lif in 1944 and directed Halfaouine.", CIN + "184", "history"),
    ("Behi", "الباهي", "Kairouan", "Filmmaker Ridha Behi was born in Kairouan in 1947.", CIN + "132", "history"),
    ("Khlifi", "الخليفي", "Soliman", "Filmmaker Omar Khlifi was born in Soliman in 1934 and directed L'Aube.", CIN + "836", "history"),
    ("Ben Ammar", "بن عمار", "Tunis", "Filmmaker Abdel-Latif Ben Ammar was born in Tunis in 1943. Producer Tarak Ben Ammar was also born in Tunis.", CIN + "139", "history"),
    ("Tlatli", "التلاتلي", "", "Moufida Tlatli directed The Silences of the Palace, released in 1994.", CIN + "1478", "history"),
    ("Bornaz", "بورنّاز", "", "Kalthoum Bornaz directed Keswa, le fil perdu in 1997.", CIN + "1478", "history"),
    ("Bouzid", "بوزيد", "", "Filmmaker Nouri Bouzid directed L'Homme de cendres, released in 1987.", CIN + "1478", "history"),
    ("Garmadi", "قرمدي", "", "Poet Salah Garmadi published Avec ou sans in 1970.", TUN, "history"),
    ("Ghachem", "غشام", "", "Poet Moncef Ghachem wrote Car vivre est un pays.", TUN, "history"),
    ("Tlili", "التليلي", "", "Tunisian writer Mustapha Tlili wrote La Rage aux tripes.", TUN, "history"),
    ("Guellouz", "قلوز", "", "Souad Guellouz is listed among modern Tunisian writers in French.", TUN, "history"),
    ("Hafsia", "حفصية", "", "Jalila Hafsia is listed among modern Tunisian writers in French.", TUN, "history"),
    ("Belhadj Yahia", "بلحاج يحيى", "", "Emna Belhadj Yahia wrote Chronique frontalière.", TUN, "history"),
    ("Djaït", "جعيط", "", "Hichem Djaït is listed among Tunisian essayists.", TUN, "history"),
    ("Talbi", "الطالبي", "", "Mohammed Talbi is listed among Tunisian essayists.", TUN, "history"),
    ("Témimi", "التميمي", "", "Abdeljelil Témimi is listed among Tunisian essayists.", TUN, "history"),
    ("Bouhdiba", "بوحديبة", "", "Abdelwahab Bouhdiba is listed among Tunisian essayists.", TUN, "history"),
    ("Chaïbi", "الشايبي", "", "Aïcha Chaïbi is listed among Tunisian writers in French.", TUN, "history"),
    ("Hedri", "الهذلي", "", "Souad Hedri is listed among Tunisian writers in French.", TUN, "history"),
    ("Ferhat", "فرحات", "", "Salah Ferhat is listed among Tunisian poets.", TUN, "history"),
    ("Chelbi", "شلبي", "", "Mustapha Chelbi wrote La Chute vers le sommet.", TUN, "history"),
    ("Mabrouk", "مبروك", "", "Ali Mabrouk founded Groupe Mabrouk, according to BIAT's group profile.", "https://www.biat.com.tn/le-groupe-mabrouk", "business"),
    ("Sellami", "السلامي", "", "Moncef Sellami founded the industrial group One Tech.", "https://ads.businessnews.com.tn/dmcads2017/2024/pdf/OTH-Un-groupe-aux-grandes-ambitions.pdf", "business"),
    ("Abdelmoula", "عبد المولى", "", "Moncef Abdelmoula founded Maille Club Group in 1976.", "https://www.mailleclubdistribution.com/notre-groupe-en", "business"),
]

def records():
    seen = set()
    for name, arabic, city, statement, url, category in ROWS:
        if not statement or name in seen:
            continue
        seen.add(name)
        yield {
            "name": name, "arabic": arabic, "aliases": ["Chebbi", "Chabbi", "Chebby"] if name == "Chabbi" else [],
            "summary": "A name appearing in documented Tunisian public history.",
            "origin": "Surname etymology and individual family lineage are not established in this record.",
            "places": [city] if city else [],
            "claims": [(category, statement, "Public source", url)],
        }
