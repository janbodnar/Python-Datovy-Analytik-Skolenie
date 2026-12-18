# Cloudflare Workers AI v Pythone

Cloudflare je americká technologická spoločnosť známa ochranou webov  
a sieťou na doručovanie obsahu (CDN). Jej platforma **Workers AI**  
sprístupňuje jazykové, embeddingové, obrazové aj zvukové modely na  
serveroch po celom svete. Nemusíte riešiť GPU ani nasadenie modelu:  
model zavoláte cez HTTP API a Cloudflare sa postará o výpočet.  

Workers AI používa rozhranie kompatibilné s OpenAI. V Pythone preto  
môžeme použiť oficiálny balík `openai` a zmeniť iba adresu API, kľúč  
a názov modelu. Volanie API nie je to isté ako lokálne spustenie modelu:  
požiadavky sa odosielajú na servery Cloudflare a spotrebúvajú **neuróny**  
(neurons) – jednotku výpočtu, ktorou Cloudflare meria spotrebu.  

Bezplatný plán (Workers Free) poskytuje **10 000 neurónov denne**  
a limit sa resetuje o 00:00 UTC. Bezplatná kvóta stačí na učenie,  
prototypy a menšie analytické úlohy. Po jej vyčerpaní ďalšie volania  
zlyhajú, kým sa kvóta na druhý deň neobnoví. Niektoré výkonné modely  
však vyžadujú platený plán – ich zoznam nájdete nižšie.  

## Dostupné modely

Názov modelu v požiadavke začína predponou `@cf/`. Na bezplatnom pláne  
sú dostupné napríklad tieto modely:  

- `@cf/openai/gpt-oss-120b` – 120-miliardový model s uvažovaním,  
  kontextom 128 000 tokenov a podporou volania funkcií. V tomto návode  
  ho používame ako predvolený model.  
- `@cf/meta/llama-3.3-70b-instruct-fp8-fast` – rýchly 70B model  
  s kontextom 24 000 tokenov, vhodný na jednoduchšie úlohy.  
- `@cf/google/gemma-4-26b-a4b-it` – lacný model s kontextom 256 000  
  tokenov, podporou obrázkov a uvažovania.  
- `@cf/mistralai/mistral-small-3.1-24b-instruct` – rýchly 24B model  
  s kontextom 128 000 tokenov, podporou obrázkov a volania funkcií.  
- `@cf/qwen/qwen3.8-27b` – 27B model s kontextom 262 144 tokenov,  
  obrázkami a uvažovaním; kvalitný, no drahší na výstupné tokeny.  

Na embeddingy (vektorové reprezentácie textu) slúžia samostatné modely:  

- `@cf/baai/bge-m3` – viacjazyčný model, vektor s 1024 rozmermi,  
- `@cf/qwen/qwen3-embedding-0.6b` – rýchly a lacný embedding model,  
- `@cf/google/embeddinggemma-2` – veľmi lacný multimodálny embedding.  

Niektoré modely sú dostupné iba na platenom pláne (Workers Paid):  
`@cf/deepseek-ai/deepseek-v4.1-flash-1214`, ďalšie varianty DeepSeek V4,  
`@cf/moonshotai/kimi-k2.6`, `@cf/moonshotai/kimi-k2.7-code`,  
`@cf/zai-org/glm-5.2`, `@cf/zai-org/glm-5.3`,  
`@cf/zai-org/glm-5.3-flash` a `@cf/thinkingmachines/inkling-2-small`.  
Na bezplatnom pláne vrátia chybu 403.  

Katalóg sa mení: modely sa pridávajú a staršie sa rušia. Napríklad  
`@cf/qwen/qwen3-30b-a3b-fp8` bol zrušený 20. novembra 2026. Pred  
použitím konkrétneho modelu si preto overte aktuálny zoznam v katalógu  
Workers AI.  

## Príprava prostredia

1. Vytvorte si účet na Cloudflare (bezplatný plán stačí).  
2. V ovládacom paneli otvorte stránku **Workers AI** a kliknite na  
   **Use REST API**.  
3. Kliknite na **Create a Workers AI API Token**, potvrďte predvolené  
   oprávnenia (`Workers AI - Read` a `Workers AI - Edit`) a token  
   vytvorte. Token sa zobrazí iba raz, preto si ho hneď skopírujte.  
4. Na tej istej stránke skopírujte aj **Account ID**.  

Obe hodnoty uložte do súboru `.env` v koreňovom priečinku projektu:  

```bash
CLOUDFLARE_ACCOUNT_ID="vaše-account-id"
CLOUDFLARE_API_TOKEN="cfut_..."
```

Súbor `.env` nikdy necommitujte do Gitu. Nainštalujte klientsku  
knižnicu a načítanie `.env`:  

```bash
uv add openai python-dotenv
```

Ak nepoužívate `uv`, nainštalujte balíky cez  
`pip install openai python-dotenv`.  

Funkcia `load_dotenv()` načíta premenné zo súboru `.env` v aktuálnom  
priečinku. Skripty preto spúšťajte z koreňového priečinka projektu.  

Návod pre DeepSeek (`deepseek.md`) číta kľúč priamo z premennej  
prostredia nastavenej v systéme. Tu zámerne používame súbor `.env`,  
aby ste videli obe bežné možnosti: `.env` drží nastavenia pohromade  
pri konkrétnom projekte, premenná prostredia zase nevyžaduje ďalší  
balík ani súbor. V oboch prípadoch token nepatrí priamo do zdrojového  
kódu ani do Gitu.  

## Vytvorenie klienta

Vytvorenie klienta použijeme v každom príklade. Kľúč a Account ID sa  
načítajú z `.env`; `base_url` ukazuje na rozhranie kompatibilné s OpenAI  
pre váš Cloudflare účet.  

```python
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"
```

Do `api_key` sa neukladá kľúč OpenAI, ale Cloudflare API token. Adresa  
`base_url` obsahuje vaše Account ID a príponu `/ai/v1`, vďaka ktorej  
fungujú štandardné metódy knižnice OpenAI. Každý ďalší príklad obsahuje  
tento úvod, aby sa dal samostatne skopírovať do nového súboru.  

## Prvý program

Najjednoduchší program odošle jednu otázku a vypíše odpoveď modelu.  
Je vhodný ako prvý test nastavenia API a tokenu.  

```python
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Napíš jednu zaujímavú vetu o Slovensku."},
    ],
    max_tokens=800,
)

print(response.choices[0].message.content)
```

Odpoveď sa nachádza v `response.choices[0].message.content`. Parameter  
`max_tokens` obmedzuje počet výstupných tokenov; pri modeli s uvažovaním  
sa do limitu počítajú aj interné tokeny uvažovania, preto ho nastavte  
radšej vyššie. Ak by bol limit príliš nízky, model by ho mohol minúť  
na uvažovanie a text by nevrátil.  

## Otázka od používateľa

Otázku nemusíme zapísať priamo do programu. Funkcia `input()` ju načíta  
z klávesnice, takže ten istý program môžeme použiť viackrát.  

```python
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

question = input("Čo sa chcete opýtať? ")
response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": question},
    ],
    max_tokens=800,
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

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "Odpovedaj stručne po slovensky."},
        {"role": "user", "content": "Prečo má Mesiac fázy?"},
    ],
    max_tokens=800,
)

print(response.choices[0].message.content)
```

Rola `system` nastavuje tón a dĺžku odpovede. Bez nej by model odpovedal  
voľnejšie a pravdepodobne v angličtine.  

## Uvažovanie

Model `gpt-oss-120b` podporuje režim uvažovania. Parameter  
`reasoning_effort` nastavuje úsilie uvažovania hodnotami `low`, `medium`  
(predvolená) a `high`. Vyššie úsilie znamená dlhšie a dôkladnejšie  
uvažovanie, ale aj viac spotrebovaných tokenov. Programu zvyčajne stačí  
zobraziť konečnú odpoveď.  

```python
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": "Vypočítaj 17 % z 240 a stručne uveď postup.",
        },
    ],
    reasoning_effort="low",
    max_tokens=1200,
)

print(response.choices[0].message.content)
```

Interné uvažovanie modelu sa nezobrazuje v `content`, no počíta sa do  
výstupných tokenov a spotreby neurónov. Pre jednoduché úlohy preto  
stačí `low`, ktoré je rýchlejšie a lacnejšie.  

## Postupné zobrazovanie odpovede

Pri `stream=True` prichádza odpoveď po častiach. To sa hodí  
pri dlhších odpovediach, pretože používateľ nemusí čakať na celý text.  

```python
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

stream = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Vysvetli rekurziu na jednoduchom príklade."},
    ],
    reasoning_effort="low",
    max_tokens=1200,
    stream=True,
)

for chunk in stream:
    text = chunk.choices[0].delta.content
    if text:
        print(text, end="", flush=True)
print()
```

Pri streamovaní sa najprv generujú tokeny uvažovania a až potom  
viditeľný text. Do `delta.content` sa dostávajú iba textové časti  
odpovede, preto podmienka `if text` preskočí prázdne prírastky.  

## Viacťahová konverzácia

Rozhranie Chat Completions je bezstavové: server si nepamätá  
predchádzajúce správy. História sa preto posiela znovu pri každom  
volaní. Po odpovedi asistenta ju pridáme do zoznamu `messages`.  

```python
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

messages = [
    {"role": "user", "content": "Ktorý vrch je najvyšší na Zemi?"},
]

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    reasoning_effort="low",
    max_tokens=1200,
)
answer = response.choices[0].message.content

print(answer)

messages.append({"role": "assistant", "content": answer})
messages.append({"role": "user", "content": "A ktorý je druhý najvyšší?"})

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    reasoning_effort="low",
    max_tokens=1200,
)
print(response.choices[0].message.content)
```

Druhé volanie už obsahuje pôvodnú otázku aj odpoveď asistenta, takže  
model vie, na čo nadväzuje. História rastie s každým kolom, a tým rastie  
aj počet vstupných tokenov. Pri dlhých rozhovoroch preto staršie správy  
skracujte alebo nahraďte zhrnutím.  

## Analýza nálady v JSON

Štruktúrovaný JSON výstup je užitočný, keď odpoveď ďalej spracúva  
program. Ukážka načíta prvú recenziu zo súboru `data/movie_reviews.csv`  
(stĺpce `id` a `review`), v pokyne výslovne žiada JSON a nastaví  
`response_format` so schémou. Pred použitím výsledku ho aj tak overíme  
parserom.  

```python
import csv
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

SYSTEM_PROMPT = (
    "Vyhodnoť náladu recenzie a vráť iba JSON. Použi formát "
    '{"sentiment": "pozitívna|neutrálna|negatívna", "score": 0.0}'
)
RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "sentiment",
        "schema": {
            "type": "object",
            "properties": {
                "sentiment": {
                    "type": "string",
                    "enum": ["pozitívna", "neutrálna", "negatívna"],
                },
                "score": {"type": "number"},
            },
            "required": ["sentiment", "score"],
            "additionalProperties": False,
        },
    },
}

with open("data/movie_reviews.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

for row in rows:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": row["review"]},
        ],
        response_format=RESPONSE_FORMAT,
        reasoning_effort="low",
        max_tokens=800,
    )

    content = response.choices[0].message.content
    if not content:
        print(row["id"], "API nevrátil JSON odpoveď.")
        continue

    result = json.loads(content)
    print(row["id"], result["sentiment"], result["score"])
```

JSON režim podporujú vybrané modely (napríklad `gpt-oss-120b`  
a `llama-3.3-70b-instruct-fp8-fast`) a nepodporuje streamovanie.  
Schéma zaručuje formát odpovede, nie jej správnosť: hodnoty môžu byť  
nesprávne, preto sa hodí ich ďalšie overenie.  

## Práca s obrázkom

Modely ako `mistral-small-3.1-24b-instruct`, `gemma-4-26b-a4b-it`  
alebo `qwen3.8-27b` prijímajú text aj obrázok v jednej správe.  
Ukážka najprv nakreslí v matplotlib stĺpcový graf populácie podľa  
kontinentov zo súboru `data/countries.csv` a uloží ho ako `graf.png`.  
Obrázok potom zakódujeme ako Base64, vložíme do dátovej URL a požiadame  
model o alternatívny text ku grafu. Na kreslenie grafu treba balík  
`matplotlib` (`uv add matplotlib`).  

```python
import base64
import os

import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/mistralai/mistral-small-3.1-24b-instruct"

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
    max_tokens=500,
)

print(response.choices[0].message.content)
```

Alternatívny text sa hodí do prezentácie, správy alebo na web, kde ho  
čítačky obrazovky prečítajú nevidiacim. Model však číta hodnoty  
z obrázka iba odhadom, preto presné čísla vždy berte z pandas.  

Dátová URL má tvar `data:image/png;base64,...` a obsahuje typ obrázka  
a zakódované dáta. Pri inom formáte upravte typ (napríklad  
`image/jpeg`). Model `mistral-small-3.1-24b-instruct` nepodporuje  
uvažovanie, preto mu parameter `reasoning_effort` neposielame.  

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
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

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
    max_tokens=1000,
)
assistant_message = response.choices[0].message

if not assistant_message.tool_calls:
    print(assistant_message.content)
else:
    messages.append(
        {
            "role": "assistant",
            "content": "",
            "tool_calls": [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": call.function.arguments,
                    },
                }
                for call in assistant_message.tool_calls
            ],
        }
    )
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
        max_tokens=1000,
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

Správu asistenta s `tool_calls` zostavíme ručne ako slovník. Pri  
posielaní späť cez OpenAI-kompatibilné rozhranie Cloudflare nastavte  
`content` na reťazec (napríklad `""`), nie `None` – inak API požiadavku  
odmietne.  

## Neuróny a náklady

Každé volanie spotrebuje určitý počet neurónov podľa modelu a počtu  
vstupných a výstupných tokenov. Bezplatný plán má 10 000 neurónov  
denne; orientačné ceny vybraných modelov (neuróny na 1 milión tokenov):  

| Model | Vstup | Výstup |
| :--- | ---: | ---: |
| `@cf/ibm-granite/granite-4.0-h-micro` | 1 542 | 10 158 |
| `@cf/google/gemma-4-26b-a4b-it` | 9 091 | 27 273 |
| `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | 26 668 | 204 805 |
| `@cf/openai/gpt-oss-120b` | 31 818 | 68 182 |
| `@cf/mistralai/mistral-small-3.1-24b-instruct` | 31 876 | 50 488 |
| `@cf/qwen/qwen3.8-27b` | 40 909 | 290 909 |
| `@cf/baai/bge-m3` (embeddingy) | 1 075 | – |

Spotrebu konkrétneho volania zobrazí objekt `usage`. Cloudflare doň  
pridáva aj položku `neurons`, ktorú môžeme prečítať cez `getattr`.  

```python
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
)
MODEL = "@cf/openai/gpt-oss-120b"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Vysvetli, čo je to medián, v jednej vete."},
    ],
    reasoning_effort="low",
    max_tokens=600,
)
print(response.choices[0].message.content)

usage = response.usage
print("Vstupné tokeny:", usage.prompt_tokens)
print("Výstupné tokeny:", usage.completion_tokens)
neurons = getattr(usage, "neurons", None)
if neurons is not None:
    print(f"Spotrebované neuróny: {neurons:.1f} z 10 000 denne")
```

Okrem denného limitu platia aj rýchlostné limity: približne 300  
požiadaviek za minútu na generovanie textu a 3 000 za minútu na  
embeddingy. Spotrebu viete znížiť stručnými pokynmi, dávkovým  
spracovaním viacerých textov v jednej požiadavke, lacnejším modelom  
na jednoduché úlohy a presunom presných výpočtov do pandas.  

## Chyby a opakovanie požiadavky

Volanie API môže zlyhať: server je preťažený, vypršal čas spojenia,  
minula sa denná kvóta neurónov alebo je nesprávny token. Knižnica  
`openai` niektoré chyby rieši sama. Parameter `max_retries` určuje,  
koľkokrát klient požiadavku automaticky zopakuje pri výpadku spojenia,  
chybe 429 a chybách servera 5xx (predvolene dvakrát, s rastúcim  
odstupom). Parameter `timeout` nastavuje, koľko sekúnd najviac čakáme  
na odpoveď. Ostatné chyby zachytíme v bloku `try/except`.  

```python
import os

import openai
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOUDFLARE_API_TOKEN"],
    base_url=(
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/v1"
    ),
    max_retries=3,
    timeout=60,
)
MODEL = "@cf/openai/gpt-oss-120b"

try:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": "Čo je štandardná odchýlka?"},
        ],
        reasoning_effort="low",
        max_tokens=800,
    )
except openai.RateLimitError:
    print("Príliš veľa požiadaviek (429). Skúste to neskôr.")
except openai.APIStatusError as error:
    print(f"API vrátilo chybu {error.status_code}: {error.message}")
except openai.APIConnectionError:
    print("Nepodarilo sa spojiť so serverom alebo vypršal čas.")
else:
    print(response.choices[0].message.content)
```

Poradie výnimiek je dôležité: `RateLimitError` je špeciálny prípad  
`APIStatusError`, preto musí byť uvedená skôr. `APIStatusError` zachytí  
všetky odpovede s chybovým kódom, napríklad 401 (nesprávny token) alebo  
403 (model dostupný iba na platenom pláne). Tieto chyby opakovanie  
nevyrieši, treba opraviť token, model alebo kód. Ani po vyčerpaní  
dennej kvóty opakovanie nepomôže; kvóta sa obnoví o 00:00 UTC.  
`APIConnectionError` pokrýva aj vypršanie času (`APITimeoutError`).  

## Zdroje

Dokumentácia sa mení spolu s modelmi a cenami, preto si pred nasadením  
overte aktuálne modely a limity v oficiálnych zdrojoch.  

- [Katalóg modelov Workers AI][models]  
- [Cenník a neuróny][pricing]  
- [Rýchlostné limity][limits]  
- [REST API a vytvorenie tokenu][rest]  
- [Rozhranie kompatibilné s OpenAI][compat]  
- [JSON režim][json]  

[models]: https://developers.cloudflare.com/workers-ai/models/
[pricing]: https://developers.cloudflare.com/workers-ai/platform/pricing/
[limits]: https://developers.cloudflare.com/workers-ai/platform/limits/
[rest]: https://developers.cloudflare.com/workers-ai/get-started/rest-api/
[compat]: https://developers.cloudflare.com/workers-ai/configuration/open-ai-compatibility/
[json]: https://developers.cloudflare.com/workers-ai/features/json-mode/
