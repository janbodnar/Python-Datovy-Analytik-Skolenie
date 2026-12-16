# DeepSeek API v Pythone

DeepSeek je čínska technologická spoločnosť známa svojimi open-source  
jazykovými modelmi. Jej API sprístupňuje modely rodiny DeepSeek V4 –  
**DeepSeek V4.1 Flash** a **DeepSeek V4 Pro** – na serveroch DeepSeek.  
Nemusíte riešiť GPU ani nasadenie modelu: model zavoláte cez HTTP API  
a DeepSeek sa postará o výpočet.

API DeepSeek používa rozhranie kompatibilné s OpenAI (a samostatne aj  
s Anthropic). V Pythone preto môžeme použiť oficiálny balík `openai`  
a zmeniť iba adresu API, kľúč a názov modelu. Volanie API nie je to isté  
ako lokálne spustenie modelu: požiadavky sa odosielajú na servery DeepSeek  
a účtujú sa podľa počtu **vstupných a výstupných tokenov**.

Na rozdiel od Cloudflare Workers AI nemá DeepSeek v cenníku bezplatnú  
dennú kvótu; API sa platí z predplateného zostatku (prípadne  
z prideleného grantu).  
Keď zostatok vyčerpáte, ďalšie volania vrátia chybu 402, kým ho nedoplníte.  
Cena závisí od modelu, počtu tokenov a od toho, či voláte v čase špičky  
alebo mimo nej. Podrobnosti nájdete v časti o tokenoch a nákladoch.

## Dostupné modely

Názov modelu v požiadavke je jednoduchý identifikátor bez predpony.  
K dispozícii sú dva modely:

- `deepseek-flash` – servírovaný verziou DeepSeek-V4.1-Flash-1214. Má  
  kontext 1 000 000 tokenov, maximálny výstup 384 000 tokenov a podporuje  
  režim uvažovania aj režim bez uvažovania, JSON výstup, volanie funkcií  
  a obrázky (vision). Je najlacnejší a v tomto návode ho používame ako  
  predvolený model.  
- `deepseek-v4-pro` – servírovaný verziou DeepSeek-V4-Pro-0813. Má rovnaký  
  kontext a maximálny výstup, podporuje uvažovanie, JSON výstup a volanie  
  funkcií, ale **nepodporuje obrázky**. Je výkonnejší a drahší; hodí sa  
  na náročnejšie úlohy.

Staršie názvy `deepseek-chat` a `deepseek-reasoner` boli zrušené  
24. júla 2026. Názvy `deepseek-v4-flash` a `deepseek-v4-flash-vision-exp`  
API ešte prijíma, no ich požiadavky obsluhuje najnovší `deepseek-flash`  
a účtuje sa cena Flash.

DeepSeek API neposkytuje samostatný model na **embeddingy** (vektorové  
reprezentácie textu). Ak ich potrebujete, musíte použiť iného poskytovateľa  
alebo lokálny model. Katalóg a ceny sa môžu zmeniť, preto si pred použitím  
overte aktuálny zoznam v dokumentácii alebo cez `client.models.list()`.

## Príprava prostredia

1. Vytvorte si účet na [platform.deepseek.com](https://platform.deepseek.com/)  
   a doplňte si zostatok (API je platené).  
2. Otvorte stránku **API keys**  
   ([platform.deepseek.com/api_keys](https://platform.deepseek.com/api_keys))  
   a kliknutím na **Create new API key** vytvorte kľúč. Hneď si ho  
   skopírujte, pretože sa už nemusí zobraziť celý.  

Kľúč sa načíta z premennej prostredia `DEEPSEEK_API_KEY`. V tomto projekte  
je už nastavená v operačnom systéme. Ak projekt spúšťate inde, nastavte ju  
v shelli pred spustením skriptu:

```bash
export DEEPSEEK_API_KEY="sk-..."
```

Návod pre Cloudflare (`cloudflare.md`) načítava kľúče zo súboru `.env`  
cez knižnicu `python-dotenv`. Tu zámerne používame iný spôsob, aby ste  
videli obe bežné možnosti: premenná prostredia nastavená v systéme  
nevyžaduje ďalší balík ani súbor v projekte, súbor `.env` zase drží  
nastavenia pohromade pri konkrétnom projekte. V oboch prípadoch kľúč  
nepatrí priamo do zdrojového kódu ani do Gitu.

Nainštalujte klientsku knižnicu:

```bash
uv add openai
```

Ak nepoužívate `uv`, nainštalujte balík cez `pip install openai`.  
Skripty spúšťajte z koreňového priečinka projektu, aby našli priečinok  
`data/`.

## Vytvorenie klienta

Vytvorenie klienta použijeme v každom príklade. Kľúč sa načíta z prostredia  
a `base_url` ukazuje na rozhranie DeepSeek kompatibilné s OpenAI.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"
```

Do `api_key` sa neukladá kľúč OpenAI, ale DeepSeek API kľúč. Adresa  
`base_url` je `https://api.deepseek.com`; knižnica OpenAI k nej sama  
pripája cestu `/chat/completions`, takže fungujú štandardné metódy  
knižnice. Každý ďalší príklad obsahuje tento úvod, aby sa dal samostatne  
skopírovať do nového súboru.

## Prvý program

Najjednoduchší program odošle jednu otázku a vypíše odpoveď modelu.  
Je vhodný ako prvý test nastavenia API a kľúča.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Napíš jednu zaujímavú vetu o Slovensku."},
    ],
    reasoning_effort="low",
    max_tokens=1500,
)

print(response.choices[0].message.content)
```

Odpoveď sa nachádza v `response.choices[0].message.content`. Parameter  
`max_tokens` obmedzuje počet výstupných tokenov; pri modeli s uvažovaním  
sa do limitu počítajú aj interné tokeny uvažovania, preto ho nastavte  
radšej vyššie. Ak by bol limit príliš nízky, model by ho mohol minúť  
na uvažovanie a text by nevrátil. DeepSeek má uvažovanie predvolene  
zapnuté s úsilím `high`; parameter `reasoning_effort="low"` ho zrýchli  
a zlacní.

## Otázka od používateľa

Otázku nemusíme zapísať priamo do programu. Funkcia `input()` ju načíta  
z klávesnice, takže ten istý program môžeme použiť viackrát.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

question = input("Čo sa chcete opýtať? ")
response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": question},
    ],
    reasoning_effort="low",
    max_tokens=1500,
)

print(response.choices[0].message.content)
```

Text zadaný používateľom sa vloží do správy s rolou `user` a odošle sa  
modelu rovnako ako v predchádzajúcom príklade.

## Jednoduchý chat

Každá požiadavka obsahuje zoznam správ. Správa `system` určuje  
požadované správanie asistenta a správa `user` obsahuje otázku.  
Odpoveď nájdeme v prvom výbere (`choices[0]`).

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "Odpovedaj stručne po slovensky."},
        {"role": "user", "content": "Prečo má Mesiac fázy?"},
    ],
    reasoning_effort="low",
    max_tokens=1500,
)

print(response.choices[0].message.content)
```

Rola `system` nastavuje tón a dĺžku odpovede. Bez nej by model odpovedal  
voľnejšie a mohol by odpovedať v angličtine.

## Uvažovanie

Model `deepseek-flash` podporuje režim uvažovania, ktorý je predvolene  
zapnutý. Parameter `reasoning_effort` nastavuje úsilie uvažovania  
hodnotami `none`, `low`, `high` a `max` (predvolené je `high`). Hodnota  
`none` uvažovanie vypne; hodnoty `minimal`, `medium` a `xhigh` sú  
prijaté ako aliasy pre `low`, respektíve `high`. Uvažovanie možno vypnúť  
aj parametrom `extra_body={"thinking": {"type": "disabled"}}`. Vyššie  
úsilie znamená dlhšie a dôkladnejšie uvažovanie, ale aj viac  
spotrebovaných tokenov. Programu zvyčajne stačí zobraziť konečnú odpoveď.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": "Vypočítaj 17 % z 240 a stručne uveď postup.",
        },
    ],
    reasoning_effort="low",
    max_tokens=1500,
)

print(response.choices[0].message.content)
```

Interné uvažovanie modelu sa nezobrazuje v `content`, ale v samostatnom  
poli `response.choices[0].message.reasoning_content`. Počíta sa do  
výstupných tokenov (`usage.completion_tokens`) a do limitu `max_tokens`;  
jeho presný počet nájdete v `usage.completion_tokens_details.reasoning_tokens`.  
Pre jednoduché úlohy preto stačí `low`, prípadne `none` s vypnutým  
uvažovaním, ktoré je najrýchlejšie a najlacnejšie.

## Postupné zobrazovanie odpovede

Pri `stream=True` prichádza odpoveď po častiach. To sa hodí  
pri dlhších odpovediach, pretože používateľ nemusí čakať na celý text.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

stream = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Vysvetli rekurziu na jednoduchom príklade."},
    ],
    reasoning_effort="low",
    max_tokens=2500,
    stream=True,
)

for chunk in stream:
    text = chunk.choices[0].delta.content
    if text:
        print(text, end="", flush=True)
print()
```

Pri streamovaní sa najprv generujú tokeny uvažovania, ktoré prichádzajú  
v `delta.reasoning_content`, a až potom viditeľný text v `delta.content`.  
Do `content` sa dostávajú iba textové časti odpovede, preto podmienka  
`if text` preskočí prázdne prírastky.

## Viacťahová konverzácia

Rozhranie Chat Completions je bezstavové: server si nepamätá  
predchádzajúce správy. História sa preto posiela znovu pri každom  
volaní. Po odpovedi asistenta ju pridáme do zoznamu `messages`.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

messages = [
    {"role": "user", "content": "Ktorý vrch je najvyšší na Zemi?"},
]

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    reasoning_effort="low",
    max_tokens=2000,
)
answer = response.choices[0].message.content

print(answer)

messages.append({"role": "assistant", "content": answer})
messages.append({"role": "user", "content": "A ktorý je druhý najvyšší?"})

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    reasoning_effort="low",
    max_tokens=2000,
)
print(response.choices[0].message.content)
```

Druhé volanie už obsahuje pôvodnú otázku aj odpoveď asistenta, takže  
model vie, na čo nadväzuje. Pri režime bez nástrojov sa `reasoning_content`  
starších kôl posielať nemusí; API ho aj tak ignoruje a nepridá do kontextu.  
História rastie s každým kolom, a tým rastie aj počet vstupných tokenov.  
Pri dlhých rozhovoroch preto staršie správy skracujte alebo nahraďte  
zhrnutím. Opakujúci sa začiatok konverzácie môže DeepSeek naúčtovať  
za zvýhodnenú cenu zásahu cache.

## Analýza nálady v JSON

Štruktúrovaný JSON výstup je užitočný, keď odpoveď ďalej spracúva  
program. Ukážka načíta prvú recenziu zo súboru `data/movie_reviews.csv`  
(stĺpce `id` a `review`), v pokyne výslovne žiada JSON a nastaví  
`response_format` na `json_object`. Pred použitím výsledku ho aj tak  
overíme parserom.

```python
import csv
import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

with open("data/movie_reviews.csv", newline="", encoding="utf-8") as file:
    review = next(csv.DictReader(file))["review"]

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "system",
            "content": (
                "Vyhodnoť náladu recenzie a vráť iba JSON. Použi formát "
                '{"sentiment": "pozitívna|neutrálna|negatívna", "score": 0.0}'
            ),
        },
        {"role": "user", "content": review},
    ],
    response_format={"type": "json_object"},
    reasoning_effort="low",
    max_tokens=1500,
)

content = response.choices[0].message.content
if not content or not content.strip():
    raise RuntimeError("API nevrátil JSON odpoveď.")

print(content)

result = json.loads(content)
print(result["sentiment"], result["score"])
```

DeepSeek podporuje v `response_format` iba typ `json_object` (nie  
`json_schema`). Aby model vrátil validný JSON, musí v systémovom alebo  
používateľskom pokyne zaznieť slovo „json“ a ideálne aj príklad požadovanej  
štruktúry. Ak výstup nemožno rozpoznať ako JSON, API ne-JSON obsah nahradí  
medzerami, takže `content` môže byť prázdny aj s `finish_reason="stop"`;  
preto sa hodí prázdny obsah skontrolovať a požiadavku prípadne zopakovať.  
JSON režim zaručuje formát odpovede, nie jej správnosť: hodnoty môžu byť  
nesprávne, preto sa hodí ich ďalšie overenie. `max_tokens` nastavte dosť  
vysoko, aby sa JSON neodsekol.

## Práca s obrázkom

Model `deepseek-flash` prijíma text aj obrázok v jednej správe;  
`deepseek-v4-pro` obrázky nepodporuje. Ukážka najprv nakreslí  
v matplotlib stĺpcový graf populácie podľa kontinentov zo súboru  
`data/countries.csv` a uloží ho ako `graf.png`. Obrázok potom zakódujeme  
ako Base64, vložíme do dátovej URL a požiadame model o alternatívny text  
ku grafu. Na kreslenie grafu treba balík `matplotlib` (`uv add matplotlib`).

```python
import base64
import os

import matplotlib.pyplot as plt
import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

df = pd.read_csv("data/countries.csv")
by_continent = df.groupby("continent")["population"].sum().sort_values()

fig, ax = plt.subplots(figsize=(8, 4))
by_continent.plot.barh(ax=ax)
ax.set_title("Populácia podľa kontinentov")
ax.set_xlabel("Populácia")
ax.set_ylabel("")
fig.savefig("graf.png", bbox_inches="tight")
plt.close(fig)

with open("graf.png", "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode("ascii")

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "Napíš po slovensky krátky alternatívny text "
                        "k tomuto grafu: čo zobrazuje a aký je hlavný záver."
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{encoded_image}"
                    },
                },
            ],
        },
    ],
    reasoning_effort="low",
    max_tokens=1500,
)

print(response.choices[0].message.content)
```

Alternatívny text sa hodí do prezentácie, správy alebo na web, kde ho  
čítačky obrazovky prečítajú nevidiacim. Model však číta hodnoty  
z obrázka iba odhadom, preto presné čísla vždy berte z pandas.

Dátová URL má tvar `data:image/png;base64,...` a obsahuje typ obrázka  
a zakódované dáta. Pri inom formáte upravte typ (napríklad `image/jpeg`).  
Podporované sú formáty JPEG, PNG, GIF a WebP; typ sa zisťuje z obsahu  
súboru, nie z prípony. Namiesto Base64 môžete uviesť aj verejnú URL  
obrázka alebo odkaz na súbor nahraný cez Files API. Obrázok môže mať pri  
vložení do požiadavky najviac 32 MiB a celé telo požiadavky 48 MiB.  
Z obrázka sa počíta najviac 1024 tokenov; parameter `detail` môže byť  
`low` (zmenší obrázok na 512×512), `high`, `original` alebo `auto`.

## Volanie funkcie

Model vie navrhnúť volanie funkcie, ale funkciu sám nespúšťa. Náš  
program musí skontrolovať názov a argumenty, vykonať povolenú operáciu  
a poslať výsledok späť. Ukážka dá modelu nástroj `get_country`, ktorý  
v pandas vyhľadá krajinu v súbore `data/countries.csv` a vráti jej údaje  
vrátane hustoty zaľudnenia. Model sa rozhodne, na ktoré krajiny sa  
opýta, a presné čísla mu dodá pandas.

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

countries = pd.read_csv("data/countries.csv")


def get_country(name):
    rows = countries[countries["name"].str.lower() == name.lower()]
    if rows.empty:
        return json.dumps({"error": f"Krajina {name} sa nenašla."})
    row = rows.iloc[0].copy()
    row["density"] = round(row["population"] / row["area"], 1)
    return row.to_json(force_ascii=False)


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_country",
            "description": (
                "Vráti hlavné mesto, populáciu, rozlohu v km², kontinent "
                "a hustotu zaľudnenia (obyvatelia na km²) jednej krajiny."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": (
                            "Anglický názov krajiny, napríklad Slovakia "
                            "alebo Czech Republic."
                        ),
                    },
                },
                "required": ["name"],
            },
        },
    },
]

messages = [
    {
        "role": "user",
        "content": (
            "Porovnaj populáciu a hustotu zaľudnenia Slovenska a Maďarska."
        ),
    }
]
response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    tools=tools,
    reasoning_effort="low",
    max_tokens=1500,
)
assistant_message = response.choices[0].message

if not assistant_message.tool_calls:
    print(assistant_message.content)
else:
    messages.append(assistant_message)
    for call in assistant_message.tool_calls:
        if call.function.name != "get_country":
            raise ValueError("Model požiadal o nepovolenú funkciu.")
        args = json.loads(call.function.arguments)
        result = get_country(args["name"])
        print(f"get_country({args['name']!r}) -> {result}")
        messages.append(
            {
                "role": "tool",
                "tool_call_id": call.id,
                "content": result,
            }
        )

    final_response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        reasoning_effort="low",
        max_tokens=1500,
    )
    print(final_response.choices[0].message.content)
```

Model vráti zoznam `tool_calls` s názvom funkcie a argumentmi v podobe  
JSON reťazca, ktorý načítame cez `json.loads`. Pri porovnaní dvoch krajín  
zvyčajne požiada o dve volania naraz. Každý výsledok pošleme späť ako  
správu s rolou `tool` a príslušným `tool_call_id`. Výsledok funkcie musí  
byť text, preto riadok z pandas prevedieme na JSON metódou `to_json()`.  
Ak krajina neexistuje, funkcia vráti chybovú správu a model ju môže  
v odpovedi spomenúť.

Pri zapnutom uvažovaní a použití `tools` musí ďalšia požiadavka obsahovať  
aj `reasoning_content` predchádzajúcej odpovede asistenta; inak môže API  
vrátiť chybu 400. Najjednoduchšie je preto pridať do `messages` celý  
objekt `response.choices[0].message`, ktorý obsahuje `content`,  
`reasoning_content` aj `tool_calls`. Ak správu asistenta zostavujete  
ručne, nezabudnite do nej `reasoning_content` skopírovať. V režime bez  
uvažovania (`reasoning_effort="none"`) sa `reasoning_content` nepoužíva.

## Tokeny a náklady

Každé volanie spotrebuje vstupné a výstupné tokeny, ktoré sa účtujú podľa  
modelu. Pri vstupe sa rozlišuje **cache hit** (tokeny, ktoré už boli  
uložené v cache z predchádzajúcej podobnej požiadavky) a **cache miss**.  
Ceny sú v USD za 1 milión tokenov a líšia sa podľa toho, či voláte  
v čase špičky alebo mimo nej:

| Model | Režim | Vstup – cache hit | Vstup – cache miss | Výstup |
| :--- | :--- | ---: | ---: | ---: |
| `deepseek-flash` | mimo špičky | 0,003 | 0,15 | 0,60 |
| `deepseek-flash` | špička | 0,006 | 0,30 | 1,20 |
| `deepseek-v4-pro` | mimo špičky | 0,022 | 0,66 | 1,98 |
| `deepseek-v4-pro` | špička | 0,044 | 1,32 | 3,96 |

Špička je v pracovné dni (pondelok až piatok, okrem čínskych štátnych  
sviatkov) od 01:00 do 04:00 a od 06:00 do 10:00 UTC. Všetky ostatné hodiny  
vrátane víkendov a sviatkov sú mimo špičky a cena je polovičná. Ceny sa  
môžu zmeniť, preto si pred nasadením overte aktuálnu tabuľku.

DeepSeek automaticky zapína **context caching**: ak opakované požiadavky  
zdieľajú rovnaký začiatok (napríklad systémový pokyn a dlhý dokument),  
tento prefix sa načíta z cache za výrazne nižšiu cenu. Cache sa buduje  
automaticky a je „best effort“, teda zásah nie je zaručený. Stabilný  
prefix preto držte na začiatku správy a meňte až koniec.

Spotrebu konkrétneho volania zobrazí objekt `usage`. Obsahuje počet  
vstupných a výstupných tokenov, rozpad cache a pri uvažovaní aj počet  
tokenov uvažovania.

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
MODEL = "deepseek-flash"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Vysvetli, čo je to medián, v jednej vete."},
    ],
    reasoning_effort="low",
    max_tokens=1200,
)
print(response.choices[0].message.content)

usage = response.usage
print("Vstupné tokeny:", usage.prompt_tokens)
print("  cache hit:", usage.prompt_cache_hit_tokens)
print("  cache miss:", usage.prompt_cache_miss_tokens)
print("Výstupné tokeny:", usage.completion_tokens)
reasoning_tokens = getattr(
    usage.completion_tokens_details, "reasoning_tokens", None
)
if reasoning_tokens is not None:
    print("  z toho uvažovanie:", reasoning_tokens)
```

`usage.prompt_tokens` je súčet `prompt_cache_hit_tokens` a  
`prompt_cache_miss_tokens`. Tokeny uvažovania sú už zahrnuté vo  
`completion_tokens`. Náklady teda približne vypočítate ako vstupné tokeny  
rozdelené na cache hit a cache miss vynásobené príslušnou cenou plus  
výstupné tokeny vynásobené cenou výstupu.

Namiesto rýchlostných limitov na požiadavky za minútu má DeepSeek  
**limit súbežnosti**: pre `deepseek-flash` je to 2 500 súčasne otvorených  
požiadaviek na účet, pre `deepseek-v4-pro` 500. Po prekročení API vráti  
chybu 429. Kým sa požiadavka čaká na spustenie výpočtu, server posiela  
prázdne riadky (pri streamovaní komentáre `: keep-alive`); ak sa výpočet  
nespustí do 10 minút, spojenie sa uzavrie. Medzi ďalšie časté chyby patrí  
401 (nesprávny kľúč), 402 (nedostatok zostatku) a 422 (neplatné parametre).

Spotrebu viete znížiť stručnými pokynmi, nastavením `reasoning_effort`  
na `low` alebo `none` pri jednoduchých úlohách, lacnejším modelom  
`deepseek-flash`, dávkovým spracovaním viacerých textov v jednej  
požiadavke, opakovaním rovnakého prefixu kvôli cache a presunom presných  
výpočtov do pandas.

## Chyby a opakovanie požiadavky

Volanie API môže zlyhať: server je preťažený, vypršal čas spojenia,  
minul sa zostatok alebo je nesprávny kľúč. Knižnica `openai` niektoré  
chyby rieši sama. Parameter `max_retries` určuje, koľkokrát klient  
požiadavku automaticky zopakuje pri výpadku spojenia, chybe 429  
a chybách servera 5xx (predvolene dvakrát, s rastúcim odstupom).  
Parameter `timeout` nastavuje, koľko sekúnd najviac čakáme na odpoveď.  
Ostatné chyby zachytíme v bloku `try/except`.

```python
import os

import openai
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    max_retries=3,
    timeout=120,
)
MODEL = "deepseek-flash"

try:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": "Čo je štandardná odchýlka?"},
        ],
        reasoning_effort="low",
        max_tokens=1500,
    )
except openai.RateLimitError:
    print("Príliš veľa súbežných požiadaviek (429). Skúste to neskôr.")
except openai.APIStatusError as error:
    print(f"API vrátilo chybu {error.status_code}: {error.message}")
except openai.APIConnectionError:
    print("Nepodarilo sa spojiť so serverom alebo vypršal čas.")
else:
    print(response.choices[0].message.content)
```

Poradie výnimiek je dôležité: `RateLimitError` je špeciálny prípad  
`APIStatusError`, preto musí byť uvedená skôr. `APIStatusError` zachytí  
všetky odpovede s chybovým kódom, napríklad 401 (nesprávny kľúč),  
402 (nedostatok zostatku) alebo 422 (neplatné parametre); tieto chyby  
opakovanie nevyrieši, treba opraviť kľúč, zostatok alebo kód.  
`APIConnectionError` pokrýva aj vypršanie času (`APITimeoutError`).

## Zdroje

Dokumentácia sa mení spolu s modelmi a cenami, preto si pred nasadením  
overte aktuálne modely a limity v oficiálnych zdrojoch.

- [Prvé volanie API a prehľad][first]
- [Modely a cenník][pricing]
- [Režim uvažovania][thinking]
- [JSON výstup][json]
- [Volanie funkcií][tools]
- [Práca s obrázkom (vision)][vision]
- [Context caching][cache]
- [Tokeny a ich použitie][tokens]
- [Rýchlostné limity a súbežnosť][limits]
- [Kódy chýb][errors]

[first]: https://api-docs.deepseek.com/
[pricing]: https://api-docs.deepseek.com/quick_start/pricing/
[thinking]: https://api-docs.deepseek.com/guides/thinking_mode/
[json]: https://api-docs.deepseek.com/guides/json_mode/
[tools]: https://api-docs.deepseek.com/guides/tool_calls/
[vision]: https://api-docs.deepseek.com/guides/vision/
[cache]: https://api-docs.deepseek.com/guides/kv_cache/
[tokens]: https://api-docs.deepseek.com/quick_start/token_usage/
[limits]: https://api-docs.deepseek.com/quick_start/rate_limit/
[errors]: https://api-docs.deepseek.com/quick_start/error_codes/
