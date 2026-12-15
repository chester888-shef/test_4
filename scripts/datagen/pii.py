"""Synthetic PII generators. All values are fake; card numbers pass Luhn, IBANs pass mod-97,
so the detectors are tested on realistic shapes. Every generated value is recorded in `Recorder`
as gold for PII evaluation (value-level, independent of character offsets)."""

import random
import string


class Recorder:
    def __init__(self):
        self.items: list[dict] = []

    def add(self, kind: str, value: str) -> str:
        self.items.append({"type": kind, "value": value})
        return value


FIRST = {
    "en": ["James", "Emily", "Oliver", "Sophie", "Daniel", "Grace", "Michael", "Hannah", "Ryan", "Laura"],
    "uk": ["Олена", "Андрій", "Ірина", "Тарас", "Марія", "Олег", "Наталія", "Богдан", "Юлія", "Сергій"],
    "nl": ["Daan", "Sanne", "Lars", "Femke", "Bram", "Lotte", "Joris", "Eva", "Ruben", "Anouk"],
}
LAST = {
    "en": ["Carter", "Whitfield", "Morgan", "Ellis", "Hughes", "Barnes", "Foster", "Lambert", "Reid", "Turner"],
    "uk": ["Коваленко", "Шевчук", "Бондаренко", "Мельник", "Ткаченко", "Кравець", "Олійник", "Савчук", "Лисенко", "Руденко"],
    "nl": ["de Vries", "Jansen", "Bakker", "Visser", "Smit", "Meijer", "de Boer", "Mulder", "Bos", "Vos"],
}
LATIN_UK = {"Олена": "olena", "Андрій": "andrii", "Ірина": "iryna", "Тарас": "taras", "Марія": "mariia",
            "Олег": "oleh", "Наталія": "nataliia", "Богдан": "bohdan", "Юлія": "yuliia", "Сергій": "serhii",
            "Коваленко": "kovalenko", "Шевчук": "shevchuk", "Бондаренко": "bondarenko", "Мельник": "melnyk",
            "Ткаченко": "tkachenko", "Кравець": "kravets", "Олійник": "oliinyk", "Савчук": "savchuk",
            "Лисенко": "lysenko", "Руденко": "rudenko"}
DOMAINS = ["gmail.com", "outlook.com", "proton.me", "icloud.com", "yahoo.com"]
COMPANY_DOMAINS = ["brightpixel.io", "northwave-logistics.com", "kvitka-studio.com.ua", "groenveld-advies.nl",
                   "harbourlane.co.uk", "dnipro-soft.ua", "tulpweg-design.nl", "atlas-ops.com"]
STREETS = {
    "en": ["Baker Street", "Queens Road", "Mill Lane", "Station Road", "Elm Grove"],
    "uk": ["вул. Хрещатик", "вул. Шевченка", "просп. Перемоги", "вул. Городоцька", "вул. Садова"],
    "nl": ["Keizersgracht", "Dorpsstraat", "Kerkstraat", "Stationsweg", "Molenweg"],
}
CITIES = {
    "en": [("London", "NW1 6XE"), ("Manchester", "M1 4BT"), ("Leeds", "LS1 5DL"), ("Bristol", "BS1 4ND")],
    "uk": [("Київ", "01001"), ("Львів", "79000"), ("Харків", "61000"), ("Одеса", "65000")],
    "nl": [("Amsterdam", "1015 CJ"), ("Utrecht", "3511 AB"), ("Rotterdam", "3011 AD"), ("Groningen", "9711 LM")],
}


class PII:
    def __init__(self, rng: random.Random, rec: Recorder, lang: str):
        self.rng, self.rec, self.lang = rng, rec, lang

    # --- names (recorded as 'name', not part of the required PII set) ---
    def person(self) -> tuple[str, str]:
        return self.rng.choice(FIRST[self.lang]), self.rng.choice(LAST[self.lang])

    def name(self) -> str:
        f, l = self.person()
        return self.rec.add("name", f"{f} {l}")

    # --- email ---
    def email(self, first: str | None = None, last: str | None = None, company: bool = False) -> str:
        if first is None:
            first, last = self.person()
        f = LATIN_UK.get(first, first).lower()
        l = LATIN_UK.get(last, last).lower().replace(" ", "")
        local = self.rng.choice([f"{f}.{l}", f"{f[0]}{l}", f"{f}{self.rng.randint(1, 99)}", f"{f}_{l}"])
        domain = self.rng.choice(COMPANY_DOMAINS if company else DOMAINS)
        return self.rec.add("email", f"{local}@{domain}")

    def email_obfuscated(self) -> str:
        first, last = self.person()
        f, l = LATIN_UK.get(first, first).lower(), LATIN_UK.get(last, last).lower().replace(" ", "")
        domain = self.rng.choice(DOMAINS)
        name, tld = domain.rsplit(".", 1)
        value = self.rng.choice([
            f"{f}.{l} [at] {name} [dot] {tld}",
            f"{f}.{l} at {name} dot {tld}",
            f"{f}.{l}(at){domain}",
        ])
        return self.rec.add("email", value)

    # --- phone ---
    def phone(self) -> str:
        r = self.rng
        if self.lang == "uk":
            op = r.choice(["50", "67", "63", "93", "97"])
            n = f"{r.randint(100, 999)}{r.randint(10, 99)}{r.randint(10, 99)}"
            value = r.choice([f"+380 {op} {n[:3]} {n[3:5]} {n[5:]}", f"+380{op}{n}", f"0{op}-{n[:3]}-{n[3:5]}-{n[5:]}",
                              f"(0{op}) {n[:3]} {n[3:]}"])
        elif self.lang == "nl":
            n = f"{r.randint(10000000, 99999999)}"
            value = r.choice([f"+31 6 {n[:4]} {n[4:]}", f"06-{n}", f"06 {n[:2]} {n[2:4]} {n[4:6]} {n[6:]}",
                              f"+31 (0)6 {n}"])
        else:
            n = f"{r.randint(1000, 9999)} {r.randint(100000, 999999)}"
            value = r.choice([f"+44 7{n[1:]}", f"07{n[1:]}", f"+1 (415) {r.randint(200, 999)}-{r.randint(1000, 9999)}"])
        return self.rec.add("phone", value)

    def phone_spaced_digits(self) -> str:
        digits = "06" + "".join(str(self.rng.randint(0, 9)) for _ in range(8))
        return self.rec.add("phone", " ".join(digits))

    # --- card (Luhn-valid) ---
    @staticmethod
    def luhn_ok(number: str) -> bool:
        digits = [int(c) for c in number if c.isdigit()]
        total = 0
        for i, d in enumerate(reversed(digits)):
            if i % 2:
                d *= 2
                d -= 9 if d > 9 else 0
            total += d
        return total % 10 == 0

    def _luhn_number(self, prefix: str, length: int = 16) -> str:
        body = prefix + "".join(str(self.rng.randint(0, 9)) for _ in range(length - len(prefix) - 1))
        for check in range(10):
            if self.luhn_ok(body + str(check)):
                return body + str(check)
        raise AssertionError

    def card(self, style: str | None = None) -> str:
        num = self._luhn_number(self.rng.choice(["4", "51", "53", "55"]))
        style = style or self.rng.choice(["spaces", "plain", "dashes"])
        value = {"spaces": " ".join(num[i:i + 4] for i in range(0, 16, 4)), "plain": num,
                 "dashes": "-".join(num[i:i + 4] for i in range(0, 16, 4)),
                 "dots": ".".join(num[i:i + 4] for i in range(0, 16, 4)),
                 "split": f"{num[:8]} and then {num[8:]}"}[style]
        return self.rec.add("card", value)

    def not_a_card(self) -> str:
        """16-digit reference that FAILS Luhn: a hard negative, not recorded as PII."""
        while True:
            n = "".join(str(self.rng.randint(0, 9)) for _ in range(16))
            if not self.luhn_ok(n):
                return " ".join(n[i:i + 4] for i in range(0, 16, 4))

    # --- IBAN (mod-97 valid) ---
    def iban(self, country: str | None = None) -> str:
        country = country or {"uk": "UA", "nl": "NL", "en": "DE"}[self.lang]
        r = self.rng
        if country == "NL":
            bban = r.choice(["ABNA", "INGB", "RABO"]) + "".join(str(r.randint(0, 9)) for _ in range(10))
        elif country == "UA":
            bban = "".join(str(r.randint(0, 9)) for _ in range(25))
        else:
            bban = "".join(str(r.randint(0, 9)) for _ in range(18))
        numeric = "".join(str(int(c, 36)) for c in bban + country + "00")
        check = 98 - int(numeric) % 97
        raw = f"{country}{check:02d}{bban}"
        value = r.choice([raw, " ".join(raw[i:i + 4] for i in range(0, len(raw), 4))])
        return self.rec.add("iban", value)

    # --- address ---
    def address(self) -> str:
        r = self.rng
        street = r.choice(STREETS[self.lang])
        city, post = r.choice(CITIES[self.lang])
        num = r.randint(1, 180)
        if self.lang == "uk":
            value = f"{street}, {num}, кв. {r.randint(1, 120)}, {city}, {post}"
        elif self.lang == "nl":
            value = f"{street} {num}, {post} {city}"
        else:
            value = f"{num} {street}, {city} {post}"
        return self.rec.add("address", value)

    # --- business identifiers (not PII, used as extraction fields) ---
    def order_id(self) -> str:
        return f"TL-{self.rng.randint(100000, 999999)}"

    def invoice_id(self) -> str:
        return f"INV-2026-{self.rng.randint(10000, 99999)}"

    def ticket_ref(self) -> str:
        return f"ENG-{self.rng.randint(1000, 9999)}"

    def random_token(self, n: int = 8) -> str:
        return "".join(self.rng.choice(string.ascii_uppercase + string.digits) for _ in range(n))
