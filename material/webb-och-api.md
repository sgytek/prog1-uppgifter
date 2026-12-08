# Webben och API:er

[← Startsidan](../README.md)

## Klient och server

När du öppnar en webbsida pratar två program med varandra:

- **Klienten** (din webbläsare) skickar en **förfrågan** (request): "ge mig sidan `/`".
- **Servern** (ett program på en annan dator) skickar ett **svar** (response): HTML, bilder, data.

```
webbläsare  ── GET /weather ──▶  server
            ◀── 200 OK, data ──
```

Språket de pratar heter **HTTP**. De vanligaste förfrågningarna:

| Metod | Betyder |
|---|---|
| `GET` | hämta något |
| `POST` | skicka in något nytt |
| `PUT` | ändra något |
| `DELETE` | ta bort något |

Svaret har en **statuskod**: `200` OK, `404` hittades inte, `500` fel i servern.

## URL, port och localhost

```
http://localhost:8000/weather?city=Uppsala
└─┬┘   └───┬───┘ └┬─┘└──┬───┘└─────┬─────┘
protokoll  dator  port sökväg  parametrar
```

- **localhost** betyder "den här datorn". Klient och server körs på samma maskin.
- **Port** är ett nummer som säger vilket program på datorn som ska få förfrågan. En dator kan köra många servrar, en per port. Webbsidor använder normalt port 80 (http) och 443 (https). Under utveckling används ofta 8000.

## API och JSON

Ett **API** (Application Programming Interface) är ett sätt för program att prata med varandra. Ett webb-API svarar med data i stället för webbsidor, oftast som **JSON**:

```json
{"city": "Uppsala", "temperature": 4.5, "cloudy": true}
```

JSON ser ut nästan precis som en Python-dictionary. Hämta data från ett API med biblioteket `requests`:

```python
import requests

response = requests.get("https://api.github.com/users/octocat")
data = response.json()           # JSON becomes a dictionary
print(data["name"])
```

## Ett eget API med FastAPI

**FastAPI** är ett bibliotek för att bygga webb-API:er i Python. **uvicorn** är programmet som kör servern.

Skriv dem i `project/requirements.txt`, ett per rad, och installera på din dator i terminalen i VS Code:

```
py -m pip install -r project/requirements.txt
```

På servern installeras de från samma fil, se [Projektet](projekt.md#din-server-wsl).

`main.py`:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello from my server!"}


@app.get("/greet/{name}")
def greet(name: str):
    return {"greeting": f"Hello, {name}!"}
```

Starta servern:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

- `main:app` betyder variabeln `app` i filen `main.py`.
- `--reload` startar om servern när du sparar koden.
- `--host 0.0.0.0` gör att servern svarar på förfrågningar utifrån, inte bara inifrån WSL.

Öppna i webbläsaren:

- http://localhost:8000/
- http://localhost:8000/greet/Ada
- http://localhost:8000/docs (FastAPI gör automatiskt en sida där du kan prova ditt API)

Servern är en **process** som körs tills du trycker **Ctrl + C**.

## En webbsida med Tailwind

**HTML** bestämmer vad som finns på sidan. **CSS** bestämmer hur det ser ut. **Tailwind** är ett CSS-bibliotek där man skriver utseendet direkt som klasser. **JavaScript** gör sidan interaktiv, till exempel hämtar data från ditt API.

`static/index.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My app</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-100 p-8">
  <main class="mx-auto max-w-md rounded-xl bg-white p-6 shadow">
    <h1 class="text-2xl font-bold">Greeting</h1>
    <label for="name" class="mt-4 block">Your name</label>
    <input id="name" class="mt-1 w-full rounded border p-2">
    <button id="button" class="mt-4 rounded bg-blue-700 px-4 py-2 text-white">Greet</button>
    <p id="answer" class="mt-4 text-lg"></p>
  </main>
  <script>
    document.querySelector("#button").addEventListener("click", async () => {
      const name = document.querySelector("#name").value;
      const response = await fetch(`/greet/${encodeURIComponent(name)}`);
      const data = await response.json();
      document.querySelector("#answer").textContent = data.greeting;
    });
  </script>
</body>
</html>
```

Låt FastAPI servera sidan. Lägg till i `main.py`:

```python
from fastapi.responses import FileResponse


@app.get("/")
def index():
    return FileResponse("static/index.html")
```

(Ta bort den gamla funktionen `home`, eftersom båda använder `/`.)

## Tillgänglighet

En sida ska fungera för alla: den som ser dåligt, använder skärmläsare eller bara tangentbord.

- Varje inmatningsfält har en `<label>`.
- Tillräcklig **kontrast** mellan text och bakgrund.
- Allt går att använda med **Tab** och **Enter**.
- Bilder har en `alt`-text som beskriver dem.

Testa: i Chrome, högerklicka → **Inspektera** → fliken **Lighthouse** → **Accessibility** → **Analyze page load**. Åtgärda det som hittas.
