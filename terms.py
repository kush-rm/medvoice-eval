from models import TermReference

MEDICAL_TERMS: list[TermReference] = [
    # --- Biologics ---
    TermReference(
        id="pembrolizumab",
        name="pembrolizumab",
        phonetic_guide="pem-broe-LIZ-oo-mab",
        category="Biologic / PD-1 Inhibitor",
        mispronunciation_patterns=[
            "Stressing first syllable (PEM-bro instead of pem-BRO)",
            "Pronouncing 'zumab' as 'zoo-mab' instead of 'zyoo-mab'",
            "Omitting the 'li' syllable: 'pembroz-mab'",
        ],
    ),
    TermReference(
        id="trastuzumab",
        name="trastuzumab",
        phonetic_guide="tras-TOO-zoo-mab",
        category="Biologic / HER2 Inhibitor",
        mispronunciation_patterns=[
            "Pronouncing as 'tras-tuh-ZOO-mab' (wrong stress)",
            "Dropping the second 'u': 'trastzmab'",
            "Adding extra syllable: 'tras-too-zoo-u-mab'",
        ],
    ),
    TermReference(
        id="dupilumab",
        name="dupilumab",
        phonetic_guide="doo-PIL-oo-mab",
        category="Biologic / IL-4/IL-13 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'DUP-ih-loo-mab' instead of 'doo-PIL-oo-mab'",
            "Pronouncing 'du' as 'dyoo' instead of 'doo'",
        ],
    ),
    TermReference(
        id="secukinumab",
        name="secukinumab",
        phonetic_guide="sek-yoo-KIN-oo-mab",
        category="Biologic / IL-17A Inhibitor",
        mispronunciation_patterns=[
            "Pronouncing as 'SEK-oo-kin-mab' (wrong stress)",
            "Saying 'se-kyoo-KIN-oo-mab' vs 'sek-yoo-KIN-oo-mab'",
        ],
    ),
    TermReference(
        id="ustekinumab",
        name="ustekinumab",
        phonetic_guide="yoo-stek-IN-oo-mab",
        category="Biologic / IL-12/IL-23 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'uss-teh-KIN-oo-mab' (hard 'u')",
            "Omitting 'tek' syllable: 'yoo-kin-oo-mab'",
        ],
    ),
    TermReference(
        id="adalimumab",
        name="adalimumab",
        phonetic_guide="ay-da-LIM-yoo-mab",
        category="Biologic / TNF-alpha Inhibitor",
        mispronunciation_patterns=[
            "Saying 'ad-uh-LIM-oo-mab' (short 'a')",
            "Stressing first syllable: 'AY-da-lim-yoo-mab'",
        ],
    ),
    TermReference(
        id="rituximab",
        name="rituximab",
        phonetic_guide="ri-TUK-si-mab",
        category="Biologic / CD20 Inhibitor",
        mispronunciation_patterns=[
            "Pronouncing as 'RIT-uk-si-mab'",
            "Saying 'ri-tux-EE-mab'",
        ],
    ),
    # --- Cardiovascular ---
    TermReference(
        id="atorvastatin",
        name="atorvastatin",
        phonetic_guide="a-TOR-va-stat-in",
        category="Cardiovascular / Statin",
        mispronunciation_patterns=[
            "Saying 'AT-or-va-stat-in' (wrong stress)",
            "Pronouncing final syllable as 'teen' instead of 'tin'",
        ],
    ),
    TermReference(
        id="rosuvastatin",
        name="rosuvastatin",
        phonetic_guide="roh-SOO-va-stat-in",
        category="Cardiovascular / Statin",
        mispronunciation_patterns=[
            "Saying 'ROZ-oo-va-stat-in'",
            "Confusing with atorvastatin pronunciation pattern",
        ],
    ),
    TermReference(
        id="sacubitril",
        name="sacubitril",
        phonetic_guide="sa-KYOO-bi-tril",
        category="Cardiovascular / Neprilysin Inhibitor",
        mispronunciation_patterns=[
            "Saying 'SAK-yoo-bi-tril'",
            "Pronouncing as 'sak-oo-BIT-ril'",
        ],
    ),
    TermReference(
        id="valsartan",
        name="valsartan",
        phonetic_guide="val-SAR-tan",
        category="Cardiovascular / ARB",
        mispronunciation_patterns=[
            "Saying 'VAL-sar-tan'",
            "Pronouncing 'sartan' as 'sarten'",
        ],
    ),
    TermReference(
        id="eplerenone",
        name="eplerenone",
        phonetic_guide="eh-PLER-eh-none",
        category="Cardiovascular / Aldosterone Antagonist",
        mispronunciation_patterns=[
            "Saying 'EP-ler-ee-none'",
            "Dropping the middle 'e': 'ep-LREEN-one'",
        ],
    ),
    TermReference(
        id="ivabradine",
        name="ivabradine",
        phonetic_guide="eye-VAB-ra-deen",
        category="Cardiovascular / If Channel Blocker",
        mispronunciation_patterns=[
            "Saying 'IV-a-bra-dine'",
            "Pronouncing final syllable as 'din' instead of 'deen'",
        ],
    ),
    # --- Oncology ---
    TermReference(
        id="ibrutinib",
        name="ibrutinib",
        phonetic_guide="eye-BROO-ti-nib",
        category="Oncology / BTK Inhibitor",
        mispronunciation_patterns=[
            "Saying 'IB-roo-tin-ib'",
            "Pronouncing as 'i-BRUT-i-nib'",
        ],
    ),
    TermReference(
        id="venetoclax",
        name="venetoclax",
        phonetic_guide="VEN-eh-toe-klax",
        category="Oncology / BCL-2 Inhibitor",
        mispronunciation_patterns=[
            "Saying 've-NET-o-klax'",
            "Pronouncing 'clax' as 'clacks'",
        ],
    ),
    TermReference(
        id="nivolumab",
        name="nivolumab",
        phonetic_guide="ni-VOL-yoo-mab",
        category="Oncology / PD-1 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'NIV-o-loo-mab'",
            "Pronouncing 'vol' as 'vole'",
        ],
    ),
    TermReference(
        id="osimertinib",
        name="osimertinib",
        phonetic_guide="oh-si-MER-ti-nib",
        category="Oncology / EGFR Inhibitor",
        mispronunciation_patterns=[
            "Saying 'OS-i-mer-tin-ib'",
            "Omitting syllable: 'oh-si-MER-nib'",
        ],
    ),
    TermReference(
        id="palbociclib",
        name="palbociclib",
        phonetic_guide="pal-BOE-sy-klib",
        category="Oncology / CDK4/6 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'PAL-bo-si-klib'",
            "Pronouncing 'ciclib' as 'SIK-lib' vs 'SY-klib'",
        ],
    ),
    TermReference(
        id="lenvatinib",
        name="lenvatinib",
        phonetic_guide="len-VA-ti-nib",
        category="Oncology / Multikinase Inhibitor",
        mispronunciation_patterns=[
            "Saying 'LEN-va-ti-nib'",
            "Pronouncing as 'len-vat-IN-ib'",
        ],
    ),
    TermReference(
        id="daratumumab",
        name="daratumumab",
        phonetic_guide="dar-a-TYOO-myoo-mab",
        category="Oncology / CD38 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'DAR-a-too-moo-mab'",
            "Omitting a syllable: 'dar-a-TYOO-mab'",
        ],
    ),
    # --- Rare Disease ---
    TermReference(
        id="elosulfase_alfa",
        name="elosulfase alfa",
        phonetic_guide="el-oh-SUL-fase AL-fa",
        category="Rare Disease / Enzyme Replacement",
        mispronunciation_patterns=[
            "Saying 'EE-lo-sul-faze'",
            "Pronouncing 'alfa' as 'alpha'",
        ],
    ),
    TermReference(
        id="cerliponase_alfa",
        name="cerliponase alfa",
        phonetic_guide="ser-LIP-oh-nase AL-fa",
        category="Rare Disease / Enzyme Replacement",
        mispronunciation_patterns=[
            "Saying 'SER-li-po-nase'",
            "Mispronouncing 'cerli' as 'ker-lee'",
        ],
    ),
    TermReference(
        id="vestronidase_alfa",
        name="vestronidase alfa",
        phonetic_guide="ves-TRON-i-dase AL-fa",
        category="Rare Disease / Enzyme Replacement",
        mispronunciation_patterns=[
            "Saying 'VES-tro-ni-daze'",
            "Stressing wrong syllable: 'ves-tron-ID-ase'",
        ],
    ),
    TermReference(
        id="avalglucosidase_alfa",
        name="avalglucosidase alfa",
        phonetic_guide="av-al-GLOO-ko-si-dase AL-fa",
        category="Rare Disease / Enzyme Replacement",
        mispronunciation_patterns=[
            "Breaking word incorrectly: 'aval-GLU-co-si-dase'",
            "Saying 'av-al-gloo-KOS-i-dase'",
        ],
    ),
    TermReference(
        id="miglustat",
        name="miglustat",
        phonetic_guide="MIG-loo-stat",
        category="Rare Disease / Gaucher Disease",
        mispronunciation_patterns=[
            "Saying 'mi-GLOO-stat'",
            "Pronouncing as 'MIG-lus-tat'",
        ],
    ),
    # --- Neurology ---
    TermReference(
        id="natalizumab",
        name="natalizumab",
        phonetic_guide="na-tal-IZ-oo-mab",
        category="Neurology / Integrin Inhibitor",
        mispronunciation_patterns=[
            "Saying 'NAT-a-liz-oo-mab'",
            "Pronouncing 'iz' as 'ice'",
        ],
    ),
    TermReference(
        id="lecanemab",
        name="lecanemab",
        phonetic_guide="leh-KAN-eh-mab",
        category="Neurology / Anti-amyloid",
        mispronunciation_patterns=[
            "Saying 'LEK-a-ne-mab'",
            "Mispronouncing as 'le-CANE-mab'",
        ],
    ),
    TermReference(
        id="nusinersen",
        name="nusinersen",
        phonetic_guide="nyoo-SIN-er-sen",
        category="Neurology / SMA Treatment",
        mispronunciation_patterns=[
            "Saying 'NOO-sin-er-sen'",
            "Dropping syllable: 'nyoo-SIN-sen'",
        ],
    ),
    TermReference(
        id="fingolimod",
        name="fingolimod",
        phonetic_guide="fin-GOL-i-mod",
        category="Neurology / S1P Modulator",
        mispronunciation_patterns=[
            "Saying 'FIN-go-li-mod'",
            "Pronouncing 'goli' as 'GO-lee'",
        ],
    ),
    # --- Infectious Disease ---
    TermReference(
        id="remdesivir",
        name="remdesivir",
        phonetic_guide="rem-DES-i-veer",
        category="Infectious Disease / Antiviral",
        mispronunciation_patterns=[
            "Saying 'rem-DE-si-vir' (short 'i')",
            "Pronouncing as 'REM-de-si-veer'",
        ],
    ),
    TermReference(
        id="nirmatrelvir",
        name="nirmatrelvir",
        phonetic_guide="neer-MAT-rel-veer",
        category="Infectious Disease / Protease Inhibitor",
        mispronunciation_patterns=[
            "Saying 'NIR-ma-trel-vir'",
            "Breaking incorrectly: 'nir-MAT-rel-ver'",
        ],
    ),
    TermReference(
        id="dolutegravir",
        name="dolutegravir",
        phonetic_guide="doe-LOO-teh-gra-veer",
        category="Infectious Disease / HIV Integrase Inhibitor",
        mispronunciation_patterns=[
            "Saying 'DOL-oo-teh-gra-vir'",
            "Stressing wrong syllable: 'dol-oo-TEG-ra-veer'",
        ],
    ),
    # --- Endocrinology ---
    TermReference(
        id="semaglutide",
        name="semaglutide",
        phonetic_guide="sem-a-GLOO-tide",
        category="Endocrinology / GLP-1 Agonist",
        mispronunciation_patterns=[
            "Saying 'SEM-a-glut-ide'",
            "Pronouncing 'glut' as 'gloot'",
        ],
    ),
    TermReference(
        id="tirzepatide",
        name="tirzepatide",
        phonetic_guide="ter-ZEP-a-tide",
        category="Endocrinology / GIP/GLP-1 Agonist",
        mispronunciation_patterns=[
            "Saying 'TIR-ze-pa-tide'",
            "Mispronouncing as 'tir-ZEP-ah-teed'",
        ],
    ),
    TermReference(
        id="canagliflozin",
        name="canagliflozin",
        phonetic_guide="kan-a-gli-FLOE-zin",
        category="Endocrinology / SGLT-2 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'CAN-a-gli-flo-zin'",
            "Pronouncing 'flozin' as 'flo-ZEEN'",
        ],
    ),
    TermReference(
        id="empagliflozin",
        name="empagliflozin",
        phonetic_guide="em-pa-gli-FLOE-zin",
        category="Endocrinology / SGLT-2 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'EM-pa-gli-flo-zin'",
            "Confusing stress pattern with canagliflozin",
        ],
    ),
    # --- Immunology / Rheumatology ---
    TermReference(
        id="abatacept",
        name="abatacept",
        phonetic_guide="a-BAT-a-sept",
        category="Immunology / T-cell Costimulation Blocker",
        mispronunciation_patterns=[
            "Saying 'AB-a-ta-sept'",
            "Pronouncing as 'a-ba-ta-SEPT'",
        ],
    ),
    TermReference(
        id="tocilizumab",
        name="tocilizumab",
        phonetic_guide="toe-si-LIZ-oo-mab",
        category="Immunology / IL-6 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'TOE-si-li-zoo-mab'",
            "Stressing incorrectly: 'to-SIL-i-zoo-mab'",
        ],
    ),
    TermReference(
        id="ixekizumab",
        name="ixekizumab",
        phonetic_guide="ix-eh-KIZ-oo-mab",
        category="Immunology / IL-17A Inhibitor",
        mispronunciation_patterns=[
            "Saying 'IX-eh-ki-zoo-mab'",
            "Mispronouncing 'ix' as 'icks' vs 'ix'",
        ],
    ),
    # --- Clinical Terms ---
    TermReference(
        id="tachycardia",
        name="tachycardia",
        phonetic_guide="tak-i-KAR-dee-a",
        category="Clinical Term / Cardiology",
        mispronunciation_patterns=[
            "Saying 'TAY-ki-kar-dee-a'",
            "Pronouncing 'tachy' as 'tacky'",
        ],
    ),
    TermReference(
        id="anaphylaxis",
        name="anaphylaxis",
        phonetic_guide="an-a-fi-LAK-sis",
        category="Clinical Term / Immunology",
        mispronunciation_patterns=[
            "Saying 'an-a-FI-lak-sis'",
            "Pronouncing 'phylaxis' as 'fye-LAK-sis'",
        ],
    ),
    TermReference(
        id="pharmacokinetics",
        name="pharmacokinetics",
        phonetic_guide="far-ma-koe-ki-NET-iks",
        category="Clinical Term / Pharmacology",
        mispronunciation_patterns=[
            "Saying 'far-MA-ko-ki-net-ics'",
            "Omitting 'phar' correctly: treating 'ph' as 'p'",
        ],
    ),
    TermReference(
        id="contraindicated",
        name="contraindicated",
        phonetic_guide="kon-tra-IN-di-kay-ted",
        category="Clinical Term / General",
        mispronunciation_patterns=[
            "Saying 'contra-IN-di-cat-id'",
            "Stressing wrong syllable: 'KON-tra-in-di-ca-ted'",
        ],
    ),
    TermReference(
        id="bioavailability",
        name="bioavailability",
        phonetic_guide="bye-oh-a-vay-la-BIL-i-tee",
        category="Clinical Term / Pharmacology",
        mispronunciation_patterns=[
            "Saying 'BYE-o-a-VAY-la-bil-i-tee'",
            "Merging syllables: 'bio-AVAIL-bil-ity'",
        ],
    ),
    TermReference(
        id="thrombocytopenia",
        name="thrombocytopenia",
        phonetic_guide="throm-bo-sy-toe-PEE-nee-a",
        category="Clinical Term / Hematology",
        mispronunciation_patterns=[
            "Saying 'throm-BO-sy-to-pee-nee-a'",
            "Mispronouncing 'thrombo' as 'THRUM-bo'",
        ],
    ),
    TermReference(
        id="hypercholesterolemia",
        name="hypercholesterolemia",
        phonetic_guide="hye-per-ko-les-ter-ol-EE-mee-a",
        category="Clinical Term / Cardiology",
        mispronunciation_patterns=[
            "Saying 'hy-per-cho-LES-ter-ol-ee-mia'",
            "Dropping syllables in 'cholesterol'",
        ],
    ),
    TermReference(
        id="hepatotoxicity",
        name="hepatotoxicity",
        phonetic_guide="hep-a-toe-tok-SIS-i-tee",
        category="Clinical Term / Toxicology",
        mispronunciation_patterns=[
            "Saying 'HEP-a-to-TOX-i-si-tee'",
            "Mispronouncing 'hepato' as 'heh-PA-to'",
        ],
    ),
    TermReference(
        id="nephrotoxicity",
        name="nephrotoxicity",
        phonetic_guide="nef-ro-tok-SIS-i-tee",
        category="Clinical Term / Toxicology",
        mispronunciation_patterns=[
            "Saying 'NEF-ro-TOX-i-si-tee'",
            "Pronouncing 'neph' as 'nep' not 'nef'",
        ],
    ),
    TermReference(
        id="myelosuppression",
        name="myelosuppression",
        phonetic_guide="my-eh-lo-su-PRESH-un",
        category="Clinical Term / Oncology",
        mispronunciation_patterns=[
            "Saying 'MY-eh-lo-SUP-pres-ion'",
            "Mispronouncing 'myelo' as 'MY-lo'",
        ],
    ),
    TermReference(
        id="immunosuppression",
        name="immunosuppression",
        phonetic_guide="im-yoo-no-su-PRESH-un",
        category="Clinical Term / Immunology",
        mispronunciation_patterns=[
            "Saying 'IM-myoo-no-sup-PRES-shun'",
            "Pronouncing 'immuno' as 'im-MOO-no'",
        ],
    ),
    # --- More Oncology ---
    TermReference(
        id="bortezomib",
        name="bortezomib",
        phonetic_guide="bor-TEZ-oh-mib",
        category="Oncology / Proteasome Inhibitor",
        mispronunciation_patterns=[
            "Saying 'BOR-teh-zo-mib'",
            "Pronouncing final syllable as 'meeb'",
        ],
    ),
    TermReference(
        id="carfilzomib",
        name="carfilzomib",
        phonetic_guide="kar-FIL-zo-mib",
        category="Oncology / Proteasome Inhibitor",
        mispronunciation_patterns=[
            "Saying 'CAR-fil-zo-mib'",
            "Mispronouncing 'car' as 'care'",
        ],
    ),
    TermReference(
        id="polatuzumab_vedotin",
        name="polatuzumab vedotin",
        phonetic_guide="pol-a-TOO-zoo-mab ve-DOE-tin",
        category="Oncology / ADC",
        mispronunciation_patterns=[
            "Saying 'POL-a-too-zoo-mab'",
            "Pronouncing 'vedotin' as 'VEE-do-tin'",
        ],
    ),
    # --- Pulmonology ---
    TermReference(
        id="mepolizumab",
        name="mepolizumab",
        phonetic_guide="mep-oh-LIZ-oo-mab",
        category="Pulmonology / IL-5 Inhibitor",
        mispronunciation_patterns=[
            "Saying 'MEP-o-li-zoo-mab'",
            "Stressing incorrectly: 'me-POL-iz-oo-mab'",
        ],
    ),
    TermReference(
        id="benralizumab",
        name="benralizumab",
        phonetic_guide="ben-RAL-i-zoo-mab",
        category="Pulmonology / IL-5Rα Inhibitor",
        mispronunciation_patterns=[
            "Saying 'BEN-ra-li-zoo-mab'",
            "Pronouncing 'rali' as 'RAY-li'",
        ],
    ),
    TermReference(
        id="tezepelumab",
        name="tezepelumab",
        phonetic_guide="tez-EH-pel-oo-mab",
        category="Pulmonology / TSLP Inhibitor",
        mispronunciation_patterns=[
            "Saying 'TEZ-e-pe-loo-mab'",
            "Mispronouncing 'teze' as 'TEEZ'",
        ],
    ),
]

TERMS_BY_ID: dict[str, TermReference] = {term.id: term for term in MEDICAL_TERMS}


def get_term(term_id: str) -> TermReference | None:
    return TERMS_BY_ID.get(term_id)


def get_all_terms() -> list[TermReference]:
    return MEDICAL_TERMS
