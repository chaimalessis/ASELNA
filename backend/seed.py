"""Small, deliberately conservative starter dataset. Claims are about named people."""
RECORDS = [
    {
        "name": "Bourguiba", "arabic": "بورقيبة", "aliases": ["Bourguiba"],
        "summary": "A surname appearing in Tunisia's modern political history.",
        "origin": "Surname etymology has not been established in this dataset.",
        "places": ["Monastir"],
        "claims": [
            ("history", "Habib Bourguiba was officially born in Monastir in 1903.", "Habib Bourguiba Foundation", "https://www.bourguiba.com/language/en/biography/"),
            ("history", "The foundation describes his family as part of the Tunisian Sahel middle class.", "Habib Bourguiba Foundation", "https://www.bourguiba.com/language/en/biography/"),
        ],
    },
    {
        "name": "Nouira", "arabic": "نويرة", "aliases": ["Nwaira"],
        "summary": "A surname associated with a prominent Tunisian political figure.",
        "origin": "Surname etymology has not been established in this dataset.",
        "places": ["Monastir"],
        "claims": [
            ("history", "Tunisian politician Hédi Nouira was born in Monastir in 1911.", "Larousse", "https://www.larousse.fr/encyclopedie/personnage/Hedi_Nouira/135630"),
        ],
    },
    {
        "name": "Ben Ayed", "arabic": "بن عياد", "aliases": ["Benaïed", "Ben Aïed", "Ben Ayed"],
        "summary": "A surname appearing in Tunisian business history.",
        "origin": "The name contains the Arabic patronymic element Ben. A specific lineage has not been established.",
        "places": ["Sfax"],
        "claims": [
            ("business", "Abdelwaheb Ben Ayed was a founder of Poulina Group.", "Webmanagercenter", "https://www.webmanagercenter.com/2019/04/05/433241/la-tunisie-en-deuil-abdelwaheb-ben-ayed-fondateur-du-groupe-poulina-nous-a-quitte/"),
            ("history", "An AFD study describes Abdelwahab Ben Ayed as born in Sfax in 1938.", "Agence française de développement", "https://www.afd.fr/sites/default/files/imported-files/17-notes-documents.pdf"),
        ],
    },
]
