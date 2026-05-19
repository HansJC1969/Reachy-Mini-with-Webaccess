# Finance Plugin Cheatsheet 💰
> Alle installierten Plugins für deinen Reachy Mini – erklärt für Einsteiger
> Schwerpunkt: ETFs · Aktien · Krypto

---

## Was ist ein Plugin?

Ein Plugin ist ein Zusatz-Werkzeug, das deinem Reachy Mini erlaubt, Dinge zu tun, die er ohne es nicht könnte – zum Beispiel aktuelle Preise aus dem Internet holen. Du redest ganz normal mit dem Roboter, und er entscheidet selbst, wann er das Plugin benutzt.

---

## Installierte Plugins

### 1. `web_search` – Websuche (Powered by Tavily)

| Eigenschaft | Details |
|---|---|
| **Plugin-Name** | `web_search` |
| **Betrieben von** | Tavily (KI-optimierte Suchmaschine) |
| **Aktiviert durch** | `TAVILY_API_KEY` in der `.env`-Datei |
| **Max. Ergebnisse** | 3 aktuelle Quellen pro Anfrage |
| **Besonderheit** | Liefert Echtzeit-Daten – kein veraltetes Trainingswissen |

**Kurzbeschreibung:** Dieses Plugin lässt deinen Reachy Mini das Internet in Echtzeit durchsuchen. Ohne dieses Plugin kennt der Roboter nur Informationen aus seiner Trainingszeit (Vergangenheit). Mit dem Plugin bekommt er aktuelle Kurse, News und Daten – so als würde er für dich schnell googeln.

---

## Konkrete Befehle – Finanz-Beispiele

> **So funktioniert es:** Du sprichst oder tippst eine Frage auf Deutsch (oder Englisch). Der Roboter erkennt automatisch, ob er das Web durchsuchen muss, und tut es dann selbst. Du musst das Plugin nicht manuell starten.

---

### Krypto (Kryptowährungen)

| Befehl / Frage | Was passiert | Wann sinnvoll |
|---|---|---|
| `„Wie hoch ist der Bitcoin-Kurs gerade?"` | Sucht den aktuellen BTC/EUR oder BTC/USD Preis | Jeden Tag vor dem Handeln – Krypto-Kurse ändern sich stündlich |
| `„Was kostet Ethereum heute?"` | Holt den aktuellen ETH-Preis | Vor dem Kauf oder Verkauf von ETH |
| `„Wie hat sich Bitcoin diese Woche entwickelt?"` | Sucht nach Kursentwicklung der letzten 7 Tage | Wenn du wissen willst, ob Krypto gerade im Auf- oder Abwärtstrend ist |
| `„Gibt es aktuelle Krypto-News?"` | Sucht nach den neuesten Schlagzeilen zu Kryptowährungen | Bei Marktunruhe – z.B. wenn du merkst, dass Kurse stark schwanken |
| `„Was ist der Fear & Greed Index für Krypto heute?"` | Holt den aktuellen Angst-und-Gier-Index | Gibt Stimmung des Marktes an: unter 25 = Panik (evtl. Kaufgelegenheit), über 75 = Gier (evtl. Vorsicht) |
| `„Welche Kryptowährungen steigen heute am stärksten?"` | Sucht Top-Gainer des Tages | Wenn du aktiv tradest und Chancen witterst |

---

### Aktien (Einzelaktien)

| Befehl / Frage | Was passiert | Wann sinnvoll |
|---|---|---|
| `„Was kostet die Apple-Aktie gerade?"` | Holt den aktuellen AAPL-Kurs | Vor dem Kauf einer Aktie oder zur schnellen Kontrolle |
| `„Wie hat sich SAP diese Woche geschlagen?"` | Sucht Kursentwicklung der SAP-Aktie | Wenn du eine deutsche DAX-Aktie beobachtest |
| `„Gibt es neue Nachrichten zu Tesla?"` | Holt aktuelle News zu Tesla (Ereignisse, die den Kurs beeinflussen) | Vor und nach Quartalszahlen oder bei Marktbewegungen |
| `„Wann sind die nächsten Quartalszahlen von Microsoft?"` | Sucht Berichtstermin (Earnings Date) | Wichtig: Kurse können an diesen Tagen stark schwanken |
| `„Hat [Firmenname] gerade eine Dividende angekündigt?"` | Sucht nach Dividendenmeldungen | Relevant wenn du auf Dividenden-Aktien setzt |
| `„Was ist das Kurs-Gewinn-Verhältnis von Amazon?"` | Sucht KGV (zeigt ob Aktie günstig oder teuer bewertet ist) | Beim Vergleich mehrerer Aktien – niedriges KGV = günstiger bewertet |

---

### ETFs (Exchange Traded Funds)

| Befehl / Frage | Was passiert | Wann sinnvoll |
|---|---|---|
| `„Wie steht der MSCI World ETF heute?"` | Sucht aktuellen Kurs des Welt-Index-ETF | Zur regelmäßigen Kontrolle deines Portfolios |
| `„Wie hat sich der S&P 500 diesen Monat entwickelt?"` | Holt Monatsperformance des US-Leitindex | Guter Überblick ob der US-Markt läuft oder schwächelt |
| `„Gibt es neue ETF-Empfehlungen für 2025?"` | Sucht aktuelle Analysen und Empfehlungen | Einmal pro Quartal – wenn du deinen Sparplan überprüfst |
| `„Was ist die TER des Vanguard FTSE All-World ETF?"` | Sucht die Gesamtkostenquote (Total Expense Ratio) | Beim Vergleich von ETFs – je niedriger die TER, desto günstiger |
| `„Wie ist der Unterschied zwischen thesaurierenden und ausschüttenden ETFs?"` | Erklärt mit aktuellen Quellen den Unterschied | Wenn du einen neuen ETF-Sparplan einrichten willst |
| `„Welche ETF-Sparpläne sind gerade bei [Bank] kostenlos?"` | Sucht aktuelle Angebote bei deiner Bank/Broker | Lohnt sich alle paar Monate – Angebote ändern sich |

---

### Allgemeine Markt-Überblicke

| Befehl / Frage | Was passiert | Wann sinnvoll |
|---|---|---|
| `„Wie läuft die Börse heute?"` | Holt Überblick über DAX, S&P 500, Nasdaq | Morgens vor dem Start – schneller Tages-Überblick |
| `„Was hat die Fed heute entschieden?"` | Sucht aktuelle Zinsentscheidung der US-Notenbank | Zinsentscheidungen beeinflussen Aktien, ETFs und Krypto stark |
| `„Gibt es aktuell eine Rezessionswarnung?"` | Sucht aktuelle Wirtschaftseinschätzungen | Wenn du überlegst, dein Portfolio defensiver aufzustellen |
| `„Wie ist der aktuelle EUR/USD-Kurs?"` | Holt den aktuellen Wechselkurs | Wichtig wenn du in US-Dollar notierende ETFs oder Aktien hast |
| `„Was ist Inflation aktuell in Deutschland?"` | Sucht aktuellen Inflationswert | Relevant für Realrendite-Berechnung deiner Investments |

---

## Wann benutzt der Roboter das Plugin – und wann nicht?

| Situation | Plugin wird genutzt? | Warum |
|---|---|---|
| Du fragst nach dem aktuellen Bitcoin-Kurs | ✅ Ja | Aktueller Preis – kann nur aus dem Internet kommen |
| Du fragst „Was ist ein ETF?" | ❌ Nein | Allgemeines Wissen – der Roboter weiß das bereits |
| Du fragst nach gestern's Börsenschlusskurs | ✅ Ja | Auch tagesaktuelle Daten benötigen Websuche |
| Du fragst „Erkläre mir Diversifikation" | ❌ Nein | Konzept-Erklärung aus dem Trainingswissen |
| Du fragst nach News zu einer Aktie | ✅ Ja | Nachrichten sind immer tagesaktuell |

---

## Technische Einrichtung (Einmalig)

Falls `web_search` nicht funktioniert, prüfe folgendes:

```bash
# 1. API-Key setzen (in der .env-Datei)
TAVILY_API_KEY=tvly-dein-key-hier

# 2. Tavily-Paket installieren (auf dem Roboter)
pip install tavily-python

# 3. Automatisches Laden aktivieren
AUTOLOAD_EXTERNAL_TOOLS=true
REACHY_MINI_EXTERNAL_TOOLS_DIRECTORY=/home/pollen/reachy-mini-with-webaccess/tools

# 4. Schnell-Deployment (alles auf einmal)
bash deploy.sh tvly-dein-api-key-hier
```

> **Kostenlosen API-Key holen:** https://app.tavily.com – kostenlos für bis zu 1.000 Suchanfragen/Monat

---

## Tipps für bessere Suchergebnisse

1. **Sei konkret:** `„Bitcoin Kurs EUR heute"` liefert bessere Ergebnisse als `„Krypto"`
2. **Zeitraum nennen:** `„S&P 500 diese Woche"` statt nur `„S&P 500"`
3. **Währung angeben:** `„Apple Aktie in Euro"` wenn du EUR-Preise willst
4. **Quellen kombinieren:** Frag ruhig mehrmals nach – z.B. erst Kurs, dann News

---

*Zuletzt aktualisiert: Mai 2026 | Plugin-Version: web_search v1.0*
