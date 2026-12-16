# DeepSeek API – príklady AI analýzy

Tento dokument nadväzuje na úvod `deepseek.md`. Obsahuje praktické  
ukážky typických analytických úloh: analýzu nálady, klasifikáciu textov,  
extrakciu štruktúrovaných údajov, sumarizáciu, extrakciu kľúčových slov,  
analýzu CSV súboru, čistenie nekonzistentných údajov, otázky na databázu  
v prirodzenom jazyku a automatickú správu.

Všetky ukážky používajú model `deepseek-flash` s nastavením  
`reasoning_effort="low"` a rozhranie kompatibilné s OpenAI. Každý  
príklad je samostatný: obsahuje načítanie kľúča z premennej prostredia,  
vytvorenie klienta a definíciu modelu, takže sa dá skopírovať do nového  
súboru. Skripty spúšťajte z koreňového priečinka projektu, kde je  
nastavený `DEEPSEEK_API_KEY` a nachádza sa priečinok `data/`.

Pri modeloch s uvažovaním sa do parametra `max_tokens` počítajú aj  
interné tokeny uvažovania. Limity v ukážkach sú preto radšej vyššie;  
keby bol limit príliš nízky, model by ho mohol vyčerpať na uvažovanie  
a nevrátil by viditeľný text.

Výsledky jazykových modelov nie sú deterministické: ten istý skript  
môže pri ďalšom spustení vrátiť mierne odlišné skóre alebo inú kategóriu  
pri hraničných prípadoch. Pri dôležitých analýzach preto výsledky  
porovnajte so vzorkou, ktorú ste overili ručne.

Všetky texty v ukážkach sa odosielajú na servery DeepSeek. Neposielajte  
do API osobné údaje (mená, e-maily, rodné čísla) ani dôverné firemné dáta,  
ak na to nemáte súhlas a právny dôvod; podľa možnosti ich pred odoslaním  
anonymizujte. Text od používateľov môže obsahovať aj pokyny pre model  
(takzvaný prompt injection), napríklad „ignoruj predchádzajúce pokyny“.  
Výstup modelu preto vždy overujte v kóde a nedávajte mu možnosť vykonať  
nebezpečnú operáciu.

## Analýza nálady

Ukážka načíta filmové recenzie zo súboru `data/movie_reviews.csv`  
(stĺpce `id` a `review`), pošle ich modelu po jednej a požiada ho  
o číselné skóre nálady od 0 do 1. Skóre zbierame do zoznamu a na konci  
vypíšeme priemernú náladu.

```python
import os

import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

reviews = pd.read_csv("data/movie_reviews.csv")
scores = []

for row in reviews.itertuples():
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": (
                    "Na škále od 0 do 1 vyhodnoť náladu tejto filmovej "
                    "recenzie. Odpovedz iba číslom.\n\n" + row.review
                ),
            }
        ],
        reasoning_effort="low",
        max_tokens=1200,
    )
    output = (response.choices[0].message.content or "").strip()
    try:
        score = float(output.replace(",", "."))
    except ValueError:
        print(f"{row.id}: neplatná odpoveď {output!r}, preskakujem")
        continue
    scores.append(score)
    print(f"{row.id}: {score}")

if scores:
    print(f"Priemerná nálada: {sum(scores) / len(scores):.2f}")
```

Model vráti iba číslo, napríklad `0.9` pre pozitívnu recenziu alebo  
`0.1` pre negatívnu. Volanie `replace(",", ".")` ošetrí desatinnú  
čiarku, ktorú modely niekedy použijú v slovenskom texte. Ak model  
nevráti nič (`content` je `None` alebo prázdny reťazec, napríklad keď  
minie limit na uvažovanie) alebo pridá k číslu text, napríklad  
`Skóre: 0.9`, prevod cez `float()` zlyhá. Blok `try/except` takú  
odpoveď vypíše a preskočí, takže jedna zlá odpoveď nezastaví celý  
výpočet. Priemer sa potom počíta iba z platných skóre. Ak sa prázdne  
odpovede opakujú, zvýšte `max_tokens`.

## Štruktúrovaný výstup nálady

Namiesto voľného textu môžeme vyžiadať JSON. Recenzie načítame  
z rovnakého súboru `data/movie_reviews.csv`, pošleme ich v jednej  
požiadavke ako očíslovaný zoznam a výsledok prevedieme na DataFrame  
knižnice pandas.

```python
import json
import os

import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

SENTIMENTS = ["pozitívna", "neutrálna", "negatívna"]

reviews = pd.read_csv("data/movie_reviews.csv")
reviews_text = "\n".join(
    f"{row.id}. {row.review}" for row in reviews.itertuples()
)

example = {
    "results": [
        {"id": 1, "sentiment": "pozitívna", "score": 0.95},
    ]
}

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Si dátový analytik. Vyhodnoť náladu každej recenzie. "
                f"sentiment je jedna z hodnôt: {', '.join(SENTIMENTS)}. "
                "score je číslo od 0 (veľmi negatívna) po 1 (veľmi "
                "pozitívna). Vráť iba JSON v tomto tvare:\n"
                + json.dumps(example, ensure_ascii=False)
            ),
        },
        {"role": "user", "content": reviews_text},
    ],
    response_format={"type": "json_object"},
    max_tokens=4000,
)

content = response.choices[0].message.content
if not content or not content.strip():
    raise RuntimeError("API nevrátil JSON odpoveď.")

df = pd.DataFrame(json.loads(content)["results"])
if not df["sentiment"].isin(SENTIMENTS).all():
    raise RuntimeError("Model vrátil neznámu náladu.")
if set(df["id"]) != set(reviews["id"]):
    raise RuntimeError("Model vynechal alebo pridal niektoré recenzie.")
df = df.sort_values("id")

print(df.to_string(index=False))
print("Počty:", df["sentiment"].value_counts().to_dict())
print("Priemerné skóre:", round(df["score"].mean(), 2))
```

DeepSeek podporuje v `response_format` iba `json_object`, nie  
`json_schema`. Namiesto veľkej JSON schémy preto stačí v systémovom  
pokyne vymenovať povolené hodnoty a ukázať malý príklad JSON. JSON  
režim zaručí validný JSON, ale nie dodržanie všetkých pravidiel. Preto  
v Pythone overíme povolené hodnoty nálady a porovnáme množinu čísel `id`  
vo výsledku s číslami v súbore, aby sme zistili, či model niektorú  
recenziu nevynechal. Dávkové spracovanie v jednej požiadavke je  
rýchlejšie ako desať samostatných volaní. Výsledný DataFrame sa hodí  
na ďalšiu agregáciu alebo graf.

## Klasifikácia požiadaviek

Klasifikácia rozdeľuje text do vopred definovaných kategórií. Ukážka  
načíta požiadavky zákazníckej podpory zo súboru `data/tickets.csv`  
(stĺpce `id` a `ticket`), zatrieďuje ich do piatich kategórií a počet  
požiadaviek v každej kategórii spočíta pomocou pandas.

```python
import json
import os

import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

CATEGORIES = ["fakturácia", "technický", "účet", "doprava", "iné"]

tickets = pd.read_csv("data/tickets.csv")
ticket_list = "\n".join(
    f"{row.id}. {row.ticket}" for row in tickets.itertuples()
)

example = {"classifications": [{"id": 1, "category": "technický"}]}

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Klasifikuj každú požiadavku zákazníckej podpory do jednej "
                f"z kategórií: {', '.join(CATEGORIES)}. "
                "Vráť iba JSON v tomto tvare:\n"
                + json.dumps(example, ensure_ascii=False)
            ),
        },
        {"role": "user", "content": ticket_list},
    ],
    response_format={"type": "json_object"},
    max_tokens=4000,
)

content = response.choices[0].message.content
if not content or not content.strip():
    raise RuntimeError("API nevrátil JSON odpoveď.")

df = pd.DataFrame(json.loads(content)["classifications"])
if not df["category"].isin(CATEGORIES).all():
    raise RuntimeError("Model vrátil neznámu kategóriu.")
if set(df["id"]) != set(tickets["id"]):
    raise RuntimeError("Model vynechal alebo pridal niektoré požiadavky.")

df = df.merge(tickets, on="id")
df["ticket"] = df["ticket"].str[:55]
df = df.sort_values("id")[["id", "ticket", "category"]]

print(df.to_string(index=False))
print("Počty:", df["category"].value_counts().to_dict())
```

Zoznam povolených kategórií je v premennej `CATEGORIES`, ktorá sa použije  
v systémovom pokyne aj pri kontrole výsledku. Keďže JSON režim DeepSeek  
schému formálne nevynucuje, ukážka povolené kategórie overí v Pythone.  
Kontrola čísel `id` pred spojením tabuliek je dôležitá: `merge()` by  
riadky s chýbajúcim alebo vymysleným `id` potichu vynechal. Ak  
potrebujete pridať kategóriu, upravte zoznam `CATEGORIES`. Vlastné  
požiadavky vložte do súboru `data/tickets.csv`.

## Extrakcia údajov

Pri extrakcii prevádzame voľný text na štruktúrovaný objekt. Ukážka  
načíta ilustratívnu správu o vývoji ekonomiky zo súboru  
`data/economic_report.txt`, pomocou knižnice Pydantic definuje model  
s vnoreným zoznamom ukazovateľov, formát výstupu ukáže v systémovom  
pokyne ako malý príklad JSON. Odpoveď načítame do objektu a ukazovatele  
vypíšeme ako tabuľku v DataFrame knižnice pandas.

```python
import json
import os

import pandas as pd
from openai import OpenAI
from pydantic import BaseModel

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

with open("data/economic_report.txt", encoding="utf-8") as file:
    text = file.read().strip()


class Indicator(BaseModel):
    indicator: str
    value: float
    unit: str
    period: str


class EconomicReport(BaseModel):
    indicators: list[Indicator]


example = {
    "indicators": [
        {
            "indicator": "Názov ukazovateľa",
            "value": 0.0,
            "unit": "%",
            "period": "Q3 2026",
        }
    ]
}

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Z textu extrahuj číselné makroekonomické ukazovatele. "
                "Pre každý uveď názov, číselnú hodnotu, jednotku a obdobie. "
                "Nezahŕňaj roky bez hodnoty, nevymýšľaj a nezaokrúhľuj. "
                "Vráť iba JSON v tomto tvare:\n"
                + json.dumps(example, ensure_ascii=False)
            ),
        },
        {"role": "user", "content": text},
    ],
    response_format={"type": "json_object"},
    max_tokens=6000,
)

content = response.choices[0].message.content
if not content or not content.strip():
    raise RuntimeError("API nevrátil JSON odpoveď.")

report = EconomicReport.model_validate_json(content)
df = pd.DataFrame([item.model_dump() for item in report.indicators])
df.columns = ["Ukazovateľ", "Hodnota", "Jednotka", "Obdobie"]
df["Hodnota"] = df["Hodnota"].map(lambda value: f"{value:g}")
print(df.to_string(index=False))
```

Súbor `data/economic_report.txt` obsahuje dlhší text s makroekonomickými  
údajmi (HDP, inflácia, nezamestnanosť, mzdy, deficit, zahraničný obchod  
a výhľad). Model z neho vytiahne 23 riadkov s ukazovateľmi. Vnorený  
model `Indicator` určuje stĺpce tabuľky: názov ukazovateľa, číselnú  
hodnotu, jednotku a obdobie. Formát výstupu ukážeme v systémovom pokyne  
ako malý príklad JSON a `model_validate_json()` overí a načíta odpoveď  
do objektu Pydantic. Keďže ide o dlhší text a model pri extrakcii aj  
uvažuje, je `max_tokens` nastavený vyššie (približne 2 700 výstupných  
tokenov vrátane uvažovania). Pydantic overí štruktúru a typy, nie  
pravdivosť: jednotky a obdobia si model môže domyslieť, preto výsledok  
pri dôležitých údajoch kontrolujte. Vlastný text vložte  
do `data/economic_report.txt`.

## Sumarizácia textu

Sumarizácia skráti dlhší text na hlavné myšlienky. Ukážka zhrnie  
ekonomickú správu zo súboru `data/economic_report.txt` pre čitateľa,  
ktorý nemá čas čítať celý text. V systémovom pokyne určíme jazyk,  
počet bodov, cieľového čitateľa a to, ako narábať s číslami.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

with open("data/economic_report.txt", encoding="utf-8") as file:
    text = file.read().strip()

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Zhrň ekonomickú správu do piatich stručných bodov "
                "po slovensky pre manažéra bez ekonomického vzdelania. "
                "Každý bod začni najdôležitejším číslom a čísla uvádzaj "
                "presne tak, ako sú v texte."
            ),
        },
        {"role": "user", "content": text},
    ],
    max_tokens=2500,
)

print(response.choices[0].message.content)
```

Model vráti päť odrážok, ktoré zachytia hlavné myšlienky správy. Pokyn  
„čísla uvádzaj presne tak, ako sú v texte“ znižuje riziko, že model  
hodnoty zaokrúhli alebo prepočíta; aj tak ich pri dôležitých správach  
porovnajte s originálom. Veľmi dlhé dokumenty rozdeľte na menšie časti,  
každú zhrňte zvlášť a výsledné zhrnutia nechajte modelom spojiť  
do jedného celku.

## Kľúčové slová v recenziách

Z textov môžeme extrahovať kľúčové slová a v pandas zistiť, ktoré  
sa opakujú najčastejšie. Ukážka pošle všetky recenzie zo súboru  
`data/movie_reviews.csv` v jednej požiadavke, pre každú získa niekoľko  
kľúčových slov a ich výskyt spočíta.

```python
import json
import os

import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

reviews = pd.read_csv("data/movie_reviews.csv")
reviews_text = "\n".join(
    f"{row.id}. {row.review}" for row in reviews.itertuples()
)

example = {"results": [{"id": 1, "keywords": ["príbeh", "herecký výkon"]}]}

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Pre každú recenziu vypíš 2 až 4 kľúčové slová, ktoré "
                "opisujú, čo recenzent hodnotí. Slová píš malými písmenami "
                "v základnom tvare (nominatív jednotného čísla). "
                "Vráť iba JSON v tvare:\n"
                + json.dumps(example, ensure_ascii=False)
            ),
        },
        {"role": "user", "content": reviews_text},
    ],
    response_format={"type": "json_object"},
    max_tokens=4000,
)

content = response.choices[0].message.content
if not content or not content.strip():
    raise RuntimeError("API nevrátil JSON odpoveď.")

df = pd.DataFrame(json.loads(content)["results"])
keywords = df.explode("keywords")["keywords"].str.strip().str.lower()

print(df.to_string(index=False))
print()
print("Najčastejšie kľúčové slová:")
print(keywords.value_counts().head(10).to_string())
```

Metóda `explode()` rozloží zoznam kľúčových slov na samostatné riadky  
a `value_counts()` spočíta, koľkokrát sa každé slovo objavilo. Pokyn  
na základný tvar je pri slovenčine dôležitý: bez neho by sa „príbeh“,  
„príbehu“ a „príbehom“ počítali ako tri rôzne slová. Pri `json_object`  
neurčuje štruktúru schéma, ale iba pokyn s príkladom, preto sa hodí  
výstup overiť a ošetriť chýbajúce kľúče. Rovnakým postupom zistíte  
najčastejšie témy v požiadavkách podpory alebo v odpovediach  
z dotazníka.

## Analýza CSV s pandas a LLM

Pri analýze tabuľky neposielajte modelu celý CSV súbor. Presné čísla  
spočítajte v pandas a modelu pošlite iba kompaktné zhrnutie, ktoré  
interpretuje. Ukážka načíta `data/countries.csv`, spočíta populáciu  
podľa kontinentov a požiada model o zistenia a návrhy grafov.

```python
import os

import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

df = pd.read_csv("data/countries.csv")

by_continent = (
    df.groupby("continent")
    .agg(
        countries=("name", "count"),
        population=("population", "sum"),
    )
    .sort_values("population", ascending=False)
)
top5 = df.nlargest(5, "population")[["name", "continent", "population"]]

summary = (
    f"Počet krajín: {len(df)}\n\n"
    f"Populácia podľa kontinentov:\n{by_continent.to_string()}\n\n"
    f"5 najľudnatejších krajín:\n{top5.to_string(index=False)}"
)

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": "Si stručný dátový analytik. Nevymýšľaj čísla.",
        },
        {
            "role": "user",
            "content": (
                summary
                + "\n\nUveď 3 hlavné zistenia a 2 návrhy vhodných grafov."
            ),
        },
    ],
    max_tokens=3000,
)

print(response.choices[0].message.content)
```

Pandas spočíta presné agregácie a model ich slovne interpretuje a navrhne  
ďalšie kroky. Model tak dostane iba niekoľko riadkov namiesto celej  
tabuľky a klesá riziko, že vymyslí nesprávne čísla. Rovnaký prístup sa  
dá použiť na ľubovoľnú tabuľku: najprv vypočítajte súhrny, priemery  
a počty v pandas, potom nechajte model vysvetliť výsledky.

## Čistenie nekonzistentných údajov

Ručne zadávané údaje bývajú nejednotné: tá istá krajina sa v tabuľke  
objaví ako „SR“, „Slovensko“ aj „slovakia“. Kým ich nezjednotíme,  
súčty podľa krajín sú nesprávne. Model nemusí čistiť každý riadok.  
Stačí mu poslať zoznam **jedinečných** hodnôt, nechať ho vytvoriť  
prevodnú tabuľku a tú potom v pandas použiť na celý stĺpec.

```python
import json
import os

import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

COUNTRIES = ["Slovensko", "Česko", "Maďarsko", "Rakúsko", "Poľsko", "neznáma"]

orders = pd.DataFrame(
    {
        "country": [
            "Slovensko", "SR", "slovakia", "Slovenská republika",
            "CZ", "Česká republika", "Czechia", "Cesko",
            "HU", "Maďarsko", "Rakusko", "Österreich",
            "PL", "Polska", "???", "Slovensko",
        ],
        "amount": [
            120, 80, 45, 60, 200, 35, 90, 15,
            70, 30, 110, 55, 40, 65, 20, 100,
        ],
    }
)

unique_values = sorted(orders["country"].unique())

example = {"mapping": [{"original": "SR", "country": "Slovensko"}]}

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Si nástroj na čistenie dát. Každej hodnote zo zoznamu "
                "priraď štandardný názov krajiny z povolených hodnôt: "
                f"{', '.join(COUNTRIES)}. Ak krajinu nevieš určiť, použi "
                "„neznáma“. Pôvodnú hodnotu skopíruj presne, vrátane "
                "veľkých písmen a diakritiky. Vráť iba JSON v tomto tvare:\n"
                + json.dumps(example, ensure_ascii=False)
            ),
        },
        {"role": "user", "content": "\n".join(unique_values)},
    ],
    response_format={"type": "json_object"},
    max_tokens=3000,
)

content = response.choices[0].message.content
if not content or not content.strip():
    raise RuntimeError("API nevrátil JSON odpoveď.")

mapping = {
    item["original"]: item["country"]
    for item in json.loads(content)["mapping"]
}

missing = set(unique_values) - set(mapping)
if missing:
    raise RuntimeError(f"Model vynechal hodnoty: {missing}")
unknown = set(mapping.values()) - set(COUNTRIES)
if unknown:
    raise RuntimeError(f"Model vrátil nepovolené názvy: {unknown}")

orders["country_clean"] = orders["country"].map(mapping)

print("Prevodná tabuľka:")
print(pd.Series(mapping).to_string())
print()
print("Tržby podľa krajín:")
print(orders.groupby("country_clean")["amount"].sum().to_string())
```

Model dostane iba 15 jedinečných hodnôt, hoci tabuľka môže mať tisíce  
riadkov. Dve kontroly overia, že prevodná tabuľka pokrýva všetky hodnoty  
a že model nevymyslel nový názov krajiny. Metóda `map()` potom tabuľku  
použije na celý stĺpec. Prevodnú tabuľku si pred použitím vždy prezrite:  
je krátka, takže chybu ľahko odhalíte, a môžete ju uložiť a použiť znova  
bez ďalšieho volania API. Hodnoty ako „SR“ alebo „CZ“ by zvládol aj  
obyčajný slovník v Pythone; model sa oplatí najmä pri preklepoch,  
cudzích jazykoch a zápisoch, na ktoré by ste pri ručnom pravidle  
nemysleli.

## Otázky na databázu v prirodzenom jazyku

Model vie prepísať otázku v slovenčine na dotaz SQL. Ukážka načíta  
`data/countries.csv` do dočasnej databázy SQLite v pamäti, opíše  
modelu štruktúru tabuľky a nechá ho napísať dotaz. Dotaz potom  
vypíšeme, overíme a spustíme cez pandas.

```python
import json
import os
import sqlite3

import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

df = pd.read_csv("data/countries.csv")
conn = sqlite3.connect(":memory:")
df.to_sql("countries", conn, index=False)
conn.execute("PRAGMA query_only = ON")

schema = (
    "Tabuľka countries so stĺpcami: name (TEXT, anglický názov krajiny), "
    "capital (TEXT), population (INTEGER), area (INTEGER, rozloha v km²), "
    "continent (TEXT). Hodnoty v stĺpci continent: "
    + ", ".join(sorted(df["continent"].unique()))
)

question = "Ktoré tri európske krajiny majú najväčšiu hustotu zaľudnenia?"

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Prepíš otázku na jeden dotaz SELECT pre SQLite. "
                f"{schema} Pri delení celých čísel použi CAST(... AS REAL). "
                'Vráť iba JSON v tvare {"sql": "SELECT ..."}.'
            ),
        },
        {"role": "user", "content": question},
    ],
    response_format={"type": "json_object"},
    max_tokens=3000,
)

content = response.choices[0].message.content
if not content or not content.strip():
    raise RuntimeError("API nevrátil JSON odpoveď.")

query = json.loads(content)["sql"]
print(query)
print()

if not query.lstrip().lower().startswith(("select", "with")):
    raise ValueError("Model nevrátil dotaz SELECT.")

result = pd.read_sql_query(query, conn)
print(result.to_string(index=False))
```

Model nevidí dáta, iba opis tabuľky. Preto mu v pokyne uvedieme názvy  
a typy stĺpcov aj skutočné hodnoty v stĺpci `continent`; inak by mohol  
hľadať „Európa“ namiesto „Europe“ a dotaz by nevrátil nič. Poznámka  
o `CAST` rieši zvláštnosť SQLite: delenie dvoch celých čísel vráti celé  
číslo, takže hustota zaľudnenia by bez nej bola zaokrúhlená nadol.

Dotaz od modelu je text, ktorý nepísal človek, preto ho nespúšťame  
naslepo. Príkaz `PRAGMA query_only = ON` prepne databázu iba na čítanie,  
kontrola začiatku dotazu prepustí iba `SELECT` a `WITH` a `sqlite3`  
odmietne viac príkazov naraz. Ani to však nezaručí, že dotaz odpovedá  
na otázku: môže použiť zlý stĺpec alebo podmienku. Vypísaný dotaz si  
preto prečítajte a pri dôležitých číslach výsledok overte v pandas.  
Pri skutočnej databáze sa pripájajte používateľom, ktorý má iba právo  
čítať.

## Automatická správa

Pravidelné správy majú stále rovnakú štruktúru: tabuľku, graf a krátky  
komentár. Čísla a graf vytvorí pandas a matplotlib, model napíše iba  
slovný komentár. Ukážka spojí všetky časti do súboru `report.md`, ktorý  
otvoríte v ľubovoľnom editore Markdown, napríklad v náhľade vo VS Code.  
Na kreslenie grafu treba balík `matplotlib` (`uv add matplotlib`).

```python
import os
from datetime import date

import matplotlib.pyplot as plt
import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

df = pd.read_csv("data/countries.csv")
by_continent = (
    df.groupby("continent")
    .agg(
        krajiny=("name", "count"),
        populacia=("population", "sum"),
        rozloha_km2=("area", "sum"),
    )
    .sort_values("populacia", ascending=False)
)
by_continent["hustota"] = (
    by_continent["populacia"] / by_continent["rozloha_km2"]
).round(1)

fig, ax = plt.subplots(figsize=(8, 4))
by_continent["populacia"].sort_values().plot.barh(ax=ax)
ax.set_title("Populácia podľa kontinentov")
ax.set_xlabel("Populácia")
ax.set_ylabel("")
fig.savefig("report_populacia.png", bbox_inches="tight")
plt.close(fig)

table = by_continent.to_string()

response = client.chat.completions.create(
    model=MODEL,
    reasoning_effort="low",
    messages=[
        {
            "role": "system",
            "content": (
                "Si dátový analytik a píšeš krátke správy pre vedenie "
                "po slovensky. Používaj iba čísla z tabuľky a nevymýšľaj "
                "ďalšie údaje."
            ),
        },
        {
            "role": "user",
            "content": (
                f"Tabuľka krajín podľa kontinentov:\n{table}\n\n"
                "Napíš odsek zhrnutia (3 až 4 vety) a potom 3 odrážky "
                "s hlavnými zisteniami. Použi Markdown bez nadpisov."
            ),
        },
    ],
    max_tokens=3000,
)
commentary = (response.choices[0].message.content or "").strip()

report = f"""# Krajiny sveta podľa kontinentov

Dátum: {date.today():%d. %m. %Y}

{commentary}

![Populácia podľa kontinentov](report_populacia.png)

## Údaje

~~~text
{table}
~~~
"""

with open("report.md", "w", encoding="utf-8") as file:
    file.write(report)

print("Správa je uložená v súbore report.md")
```

Správa má pevnú kostru, ktorú skladá Python: nadpis, dátum, graf  
a tabuľku. Model dopĺňa iba komentár medzi ne, takže sa nemôže stať,  
že by zmenil čísla v tabuľke alebo vynechal graf. Tabuľka je v bloku  
ohraničenom znakmi `~~~`, aby zostali stĺpce zarovnané. Keď sa dáta  
zmenia, stačí skript spustiť znova a dostanete aktuálnu správu;  
rovnako ho môžete spúšťať pravidelne, napríklad každý pondelok.  
Komentár si pred odoslaním prečítajte a čísla v ňom porovnajte  
s tabuľkou pod ním.

## Zdroje

- [Modely a cenník][pricing]  
- [Režim uvažovania][thinking]  
- [JSON výstup][json]  
- [Volanie funkcií][tools]  
- [Práca s obrázkom (vision)][vision]  
- [Context caching][cache]  
- [Kódy chýb][errors]  

[pricing]: https://api-docs.deepseek.com/quick_start/pricing/
[thinking]: https://api-docs.deepseek.com/guides/thinking_mode/
[json]: https://api-docs.deepseek.com/guides/json_mode/
[tools]: https://api-docs.deepseek.com/guides/tool_calls/
[vision]: https://api-docs.deepseek.com/guides/vision/
[cache]: https://api-docs.deepseek.com/guides/kv_cache/
[errors]: https://api-docs.deepseek.com/quick_start/error_codes/
