#!/usr/bin/env python3
"""Genera en/index.html da index.html.

Si modifica solo index.html, poi si lancia:  python3 tools/crea_inglese.py
Se un testo italiano non ha traduzione qui sotto, lo script si ferma e lo elenca.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEL = "+39 328 865 8346"

# Testi: italiano -> inglese
T = {
 # testata e SEO
 "Pescheria L’Ancora · Fossacesia · Pesce fresco e cucina da asporto": "Pescheria L’Ancora · Fossacesia, Abruzzo · Fresh fish and seafood takeaway",
 "Pescheria L’Ancora a Fossacesia, Via Marina 50: pesce fresco al banco e fritti e piatti di mare da asporto. Dal 2007.": "Fishmonger and seafood takeaway in Fossacesia, Abruzzo, Italy. Fresh fish at the counter, fried seafood and cooked dishes to take away. Via Marina 50, since 2007.",
 "Pescheria L’Ancora, Fossacesia: pesce fresco al banco, piatti di mare pronti da asporto": "Pescheria L’Ancora, Fossacesia: fresh fish at the counter, seafood dishes to take away",
 # avvisi
 "Menu del 31 dicembre.": "New Year’s Eve menu.",
 "Prenota per telefono.": "Order by phone.",
 "Guarda i piatti": "See the dishes",
 "31 dicembre aperti 8:00 – 19:00.": "Open 8:00 – 19:00 on 31 December.",
 "Chiusi fino al 28 dicembre.": "Closed until 28 December.",
 "Chiusi dal 1° all’11 gennaio, riapriamo martedì 12.": "Closed 1 to 11 January, reopening Tuesday 12.",
 "Orari delle feste e di gennaio": "Holiday and January hours",
 # navigazione
 "Sezioni della pagina": "Page sections",
 "Menu": "Menu",
 "Apri il menu": "Open the menu",
 "Pesce fresco": "Fresh fish",
 "Menu da asporto": "Takeaway menu",
 "Recensioni": "Reviews",
 "Orari e contatti": "Hours and contact",
 "Chiama 328 865 8346": f"Call {TEL}",
 "Chiama il 328 865 8346": f"Call {TEL}",
 "Lingua": "Language",
 # hero
 "Pescheria e gastronomia di mare · dal 2007": "Fishmonger and seafood kitchen · since 2007",
 "Pesce fresco al banco,": "Fresh fish at the counter,",
 "piatti di mare pronti da asporto.": "seafood dishes ready to take away.",
 "Al banco trovi il pescato locale dell’Adriatico. In cucina prepariamo fritti e piatti della tradizione abruzzese, pronti da portare a casa.": "At the counter you’ll find the local Adriatic catch. In the kitchen we make fried seafood and traditional Abruzzo dishes, ready to take home.",
 "Il pesce del giorno": "Today’s fish",
 "Il menu da asporto": "Takeaway menu",
 "Illustrazione: pesce fresco": "Illustration: fresh fish",
 "Al banco": "Counter",
 "Fritto misto con limone in vaschetta da asporto de L’Ancora": "Mixed fried seafood with lemon in a L’Ancora takeaway tray",
 "In cucina": "Kitchen",
 "Fritti e piatti pronti": "Ready to eat",
 # banco
 "Il banco del pesce": "The fish counter",
 "Il pescato del giorno,": "The catch of the day,",
 "scelto ogni mattina.": "chosen every morning.",
 "Dal 2007 selezioniamo il pescato dell’Adriatico, quasi esclusivamente locale, e lo vendiamo al dettaglio.": "Since 2007 we’ve been selecting fish from the Adriatic, almost all of it local, and selling it over the counter.",
 "Chiedi cosa c’è oggi": "Ask what’s in today",
 "Pescato locale": "Local catch",
 "Quasi tutto dall’Adriatico, scelto al mattino.": "Almost all from the Adriatic, chosen in the morning.",
 "Consigli al banco": "Advice at the counter",
 "Ti diciamo come pulirlo e come cucinarlo.": "We’ll tell you how to clean it and how to cook it.",
 "Cosa c’è oggi": "What’s in today",
 "Chiama e ti diciamo cosa è arrivato al banco.": "Call and we’ll tell you what has come in.",
 "Pesce": "Fish",
 "Crostacei": "Crustaceans",
 "Calamari e seppie": "Squid and cuttlefish",
 "Vongole e cozze": "Clams and mussels",
 "“Esercizio pulitissimo con banco quasi esclusivamente di pescato locale freschissimo.”": "“Spotlessly clean shop, with a counter of very fresh, almost exclusively local fish.”",
 "Alessandro M., su Google": "Alessandro M., on Google (translated from Italian)",
 # 31 dicembre
 "I nostri preparati": "From our kitchen",
 "Il menu": "The menu",
 "del 31&nbsp;dicembre.": "for New Year’s&nbsp;Eve.",
 "Scegli i piatti, prenota per telefono e concorda l’ora del ritiro.": "Choose your dishes, order by phone and agree a pick-up time.",
 "Illustrazione: fuoco d’artificio fatto di pesci, con una stella marina al centro": "Illustration: a firework made of fish, with a starfish at the centre",
 "Antipasti freddi": "Cold starters",
 "Antipasti caldi": "Hot starters",
 "Primi": "Pasta and rice",
 "Sughi": "Pasta sauces",
 "Secondi": "Main courses",
 "spigola o orata con patate": "oven-baked sea bass or sea bream with potatoes",
 "Prenota al 328 865 8346": f"Order on {TEL}",
 "Il 31 dicembre siamo aperti dalle 8:00 alle 19:00, in Via Marina 50.": "On 31 December we’re open from 8:00 to 19:00, at Via Marina 50.",
 # cucina
 "La cucina da asporto": "The takeaway kitchen",
 "Cucinati ogni giorno,": "Cooked every day,",
 "con le ricette di casa.": "from our home recipes.",
 "Fritti, piatti della tradizione abruzzese e porzioni abbondanti.": "Fried seafood, traditional Abruzzo dishes and generous portions.",
 "Come ordinare l’asporto": "How to order takeaway",
 "Dicci cosa vuoi dal menu, anche la mattina stessa.": "Tell us what you’d like from the menu, even on the same morning.",
 "Scegli l’ora del ritiro": "Choose your pick-up time",
 "Lo prepariamo per quell’ora, caldo e pronto.": "We’ll have it hot and ready for then.",
 "Passa in Via Marina 50": "Come to Via Marina 50",
 "Di fronte al Decò. Paghi al ritiro.": "Opposite the Decò supermarket. Pay when you collect.",
 "Illustrazione: fritto misto nel cono di carta": "Illustration: mixed fried seafood in a paper cone",
 "Illustrazione: seppie e piselli in tegame": "Illustration: cuttlefish and peas in a pan",
 "Illustrazione: chitarrina alla marinara": "Illustration: chitarrina pasta with seafood",
 "Illustrazione: baccalà e patate in teglia": "Illustration: salt cod and potatoes in a baking dish",
 "Illustrazione: spaghetti alle vongole": "Illustration: spaghetti with clams",
 "Illustrazione: insalata di mare": "Illustration: seafood salad",
 "Fritti": "Fried",
 "Tradizione": "Traditional",
 "Su prenotazione": "Order ahead",
 "Freddi": "Cold",
 "Il menu completo": "The full menu",
 "Scegli il menu": "Choose a menu",
 "Piatti della tradizione": "Traditional dishes",
 "Il pranzo di mare completo. Chiamaci con un po’ di anticipo e te lo prepariamo per l’ora che preferisci.": "The full seafood lunch. Call us a little ahead and we’ll have it ready for the time you prefer.",
 "Antipasti": "Starters",
 "* Alcuni prodotti, se non reperibili freschi, potrebbero essere congelati.": "* Some products may be frozen when they are not available fresh.",
 "Ordina al 328 865 8346": f"Order on {TEL}",
 "Ritiro all’ora concordata · paghi in negozio": "Pick up at the agreed time · pay in the shop",
 # recensioni
 "Lo dicono i clienti,": "What customers say,",
 "su Google e Tripadvisor.": "on Google and Tripadvisor.",
 "4,5": "4.5", "4,7": "4.7",
 "165 recensioni su Google": "165 reviews on Google",
 "30 recensioni su Tripadvisor": "30 reviews on Tripadvisor",
 "“Cibo da asporto ottimo, per freschezza del pesce, cottura perfetta, puntualità e gentilezza.”": "“Excellent takeaway food: fresh fish, perfectly cooked, on time and with kindness.”",
 "Cliente": "Customer",
 "· recensione su": "· review on",
 "Tutte le recensioni su Google": "All reviews on Google",
 "Illustrazione: pentola di sugo di pesce con cozze e pomodorini": "Illustration: a pot of fish sauce with mussels and cherry tomatoes",
 "Scegli una recensione": "Choose a review",
 "Da asporto": "Takeaway",
 "Prezzi e porzioni": "Prices and portions",
 "Come la gente del posto": "Like a local",
 "Il banco": "The counter",
 "Le vongole": "The clams",
 # orari e contatti
 "Vieni a trovarci a Fossacesia,": "Come and see us in Fossacesia,",
 "Orari di apertura": "Opening hours",
 "Lunedì": "Monday", "Martedì": "Tuesday", "Mercoledì": "Wednesday", "Giovedì": "Thursday",
 "Venerdì": "Friday", "Sabato": "Saturday", "Domenica": "Sunday", "Chiuso": "Closed",
 "25 – 28 dicembre": "25 – 28 December",
 "Gio 31 dicembre": "Thu 31 December",
 "1 – 11 gennaio": "1 – 11 January",
 "Mar 12 gennaio": "Tue 12 January",
 "riapertura": "reopening",
 "orario continuato": "open all day",
 "Negli altri giorni valgono gli orari abituali.": "Usual hours on all other days.",
 "Ordini e informazioni": "Orders and information",
 "328 865 8346": TEL,
 "Via Marina, 50 · 66022 Fossacesia (CH)": "Via Marina, 50 · 66022 Fossacesia (Chieti), Italy",
 "Sulla strada principale, di fronte al supermercato Decò": "On the main road, opposite the Decò supermarket",
 "Indicazioni": "Directions",
 # chiusura
 "dal mare alla tavola": "from the sea to the table",
 "Una telefonata,": "One phone call,",
 "per il banco e per la cucina.": "for the counter and the kitchen.",
 "Ti diciamo cosa è arrivato al banco stamattina, ti mettiamo da parte il pesce o ti prepariamo il pranzo per l’ora che scegli.": "We’ll tell you what came in this morning, set fish aside for you or have your lunch ready at the time you choose.",
 "Pescheria “L’Ancora” · dal 2007 · Via Marina 50, 66022 Fossacesia (CH)": "Pescheria “L’Ancora” · since 2007 · Via Marina 50, 66022 Fossacesia (Chieti), Italy",
 "Chiama": "Call", "Banco": "Counter",
}

# Piatti: il nome italiano resta (serve per ordinare), sotto va la spiegazione
PIATTI = {
 "Insalata misto mare": "mixed seafood salad",
 "Insalata polpo e patate": "octopus and potato salad",
 "Polpette al sugo": "polpette in tomato sauce",
 "Spiedini di salmone e gamberi": "salmon and prawn skewers",
 "Risotto alla marinara": "seafood risotto",
 "Marinara": "mixed seafood",
 "Scampi (rosso)": "langoustines, with tomato",
 "Frittura": "fried seafood",
 "Pesce al forno": "oven-baked fish",
 "Seppie e piselli": "cuttlefish with peas",
 "Fritto misto": "mixed fried seafood",
 "Chitarrina alla marinara": "square-cut pasta with seafood",
 "Baccalà e patate": "salt cod with potatoes",
 "Spaghetti alle vongole": "spaghetti with clams",
 "Insalata di mare": "seafood salad",
 "Fritto di calamari": "fried squid",
 "Calamari e scampi": "fried squid and langoustines",
 "Baccalà pastellato": "salt cod in batter",
 "Chele di granchio": "crab claws",
 "Olive ascolane": "fried stuffed olives",
 "Patatine": "chips",
 "Polpette di pesce": "fish balls",
 "Sughi vari": "a choice of pasta sauces",
 "Sauté di vongole": "sautéed clams",
 "Impepata di cozze": "mussels with black pepper",
 "Cozze alla diavola": "spicy mussels",
 "Sagnette ceci e gamberi": "short pasta with chickpeas and prawns",
 "Baccalà con patate*": "salt cod with potatoes",
 "Arrosto misto di pesce": "mixed roast fish",
 "Zuppa di pesce": "fish stew",
 "Pescatrice o razza all’acqua pazza": "monkfish or skate in a light tomato broth",
 "Spigola o orata arrosto": "roast sea bass or sea bream",
}

# Restano uguali
UGUALI = {"Pescheria L’Ancora", "Via Marina 50.", "Facebook", "Google", "Tripadvisor", "/ 5",
          "IT", "EN", "English version"}

# Sostituzioni esatte nel codice (devono esserci tutte)
CODICE = [
 ('<!doctype html>\n<html lang="it">', '<!doctype html>\n<!-- Generato da tools/crea_inglese.py: modificare index.html, non questo file -->\n<html lang="en">'),
 ('<link rel="canonical" href="https://pescherialancora.it/">', '<link rel="canonical" href="https://pescherialancora.it/en/">'),
 ('<meta property="og:url" content="https://pescherialancora.it/">', '<meta property="og:url" content="https://pescherialancora.it/en/">'),
 ('<meta property="og:locale" content="it_IT">', '<meta property="og:locale" content="en_GB">'),
 ('<meta property="og:locale:alternate" content="en_GB">', '<meta property="og:locale:alternate" content="it_IT">'),
 ("'Chiudi il menu' : 'Apri il menu'", "'Close the menu' : 'Open the menu'"),
 ('<blockquote id="rev-text" lang="it"', '<blockquote id="rev-text" lang="en"'),
 ('<span id="rev-source2">Tripadvisor</span>', '<span id="rev-source2">Tripadvisor (translated from Italian)</span>'),
 ("getElementById('rev-source2').textContent = r.source;", "getElementById('rev-source2').textContent = r.source + (r.translated ? ' (translated from Italian)' : '');"),
 ('"lang": "it", "who": "Cliente", "source": "Tripadvisor", "text": "Cibo da asporto ottimo, per freschezza del pesce, cottura perfetta, puntualità e gentilezza."',
  '"lang": "en", "translated": true, "who": "Customer", "source": "Tripadvisor", "text": "Excellent takeaway food: fresh fish, perfectly cooked, on time and with kindness."'),
 ('"lang": "it", "who": "Cliente", "source": "Tripadvisor", "text": "Pesce ottimo e prezzi inferiori a quelli della zona, puntualità, gentilezza e porzioni abbondanti. Ci tornerò sicuramente."',
  '"lang": "en", "translated": true, "who": "Customer", "source": "Tripadvisor", "text": "Excellent fish and lower prices than elsewhere in the area, punctual, kind and generous portions. I’ll definitely be back."'),
 ('"lang": "it", "who": "Alessandro M.", "source": "Google", "text": "Persone gentili e serie, esercizio pulitissimo con banco quasi esclusivamente di pescato locale freschissimo."',
  '"lang": "en", "translated": true, "who": "Alessandro M.", "source": "Google", "text": "Kind, reliable people and a spotlessly clean shop, with a counter of very fresh, almost exclusively local fish."'),
 # selettore lingua
 ('<span aria-current="true" style="background: #14324a; color: #faf6ec; border-radius: 999px; padding: 7px 13px;">IT</span><a href="en/" lang="en" hreflang="en" aria-label="English version" style="color: #14324a; text-decoration: none; border-radius: 999px; padding: 7px 13px;">EN</a>',
  '<a href="../" lang="it" hreflang="it" aria-label="Versione italiana" style="color: #14324a; text-decoration: none; border-radius: 999px; padding: 7px 13px;">IT</a><span aria-current="true" style="background: #14324a; color: #faf6ec; border-radius: 999px; padding: 7px 13px;">EN</span>'),
 ('<a href="en/" lang="en" hreflang="en" aria-label="English version" style="box-sizing', '<a href="../" lang="it" hreflang="it" aria-label="Versione italiana" style="box-sizing'),
 ('justify-content: center;">EN</a>', 'justify-content: center;">IT</a>'),
]
UGUALI |= {"Versione italiana", "Tripadvisor (translated from Italian)"}

s = (ROOT / "index.html").read_text(encoding="utf-8")
errori = []
for a, b in CODICE:
    if s.count(a) != 1:
        errori.append(f"codice trovato {s.count(a)} volte: {a[:90]}")
    s = s.replace(a, b)
s = s.replace('src="img/', 'src="../img/').replace("url(img/", "url(../img/")

def traduci(t):
    k = " ".join(t.split())
    if k in T:
        return t.replace(t.strip(), T[k])
    if k in PIATTI:
        nota = ('<span style="display: block; font-size: 15px; line-height: 20px; font-weight: 400; color: #6a5b40;">'
                + PIATTI[k] + "</span>")
        return t.replace(t.strip(), f'<span lang="it">{t.strip()}</span>{nota}')
    if k in UGUALI or not re.search(r"[A-Za-zÀ-ÿ]", re.sub(r"&\w+;", "", k)):
        return t
    if k not in set(T.values()):
        errori.append(f"manca la traduzione: {k}")
    return t

fuori = []
for pezzo in re.split(r"(<!--.*?-->|<script.*?</script>|<style.*?</style>|<[^>]+>)", s, flags=re.S):
    if pezzo.startswith("<script") and "ld+json" in pezzo:
        pezzo = re.sub(r'("description": ")([^"]+)', lambda m: m[1] + traduci(m[2]), pezzo)
    elif pezzo.startswith(("<!--", "<script", "<style")):
        pass
    elif pezzo.startswith("<"):
        pezzo = re.sub(r'(\s(?:aria-label|alt)=")([^"]+)', lambda m: m[1] + traduci(m[2]), pezzo)
        if re.search(r'(name="description"|og:title|og:description|image:alt)', pezzo):
            pezzo = re.sub(r'(content=")([^"]+)', lambda m: m[1] + traduci(m[2]), pezzo)
    else:
        pezzo = traduci(pezzo)
    fuori.append(pezzo)

if errori:
    sys.exit("en/index.html NON aggiornato:\n- " + "\n- ".join(errori))
s = "".join(fuori)
# la spigola/orata ha già la sua riga di dettaglio in italiano, tradotta sopra: niente doppione
s = s.replace(PIATTI["Pesce al forno"] + "</span><span style=\"display: block; margin: -4px", "@@DOPPIO@@</span><span style=\"display: block; margin: -4px")
s = re.sub(r'<span style="[^"]*">@@DOPPIO@@</span>', "", s)
s = s.replace("margin: -4px 0 4px; font-size: 16px", "margin: 0; font-size: 15px")
(ROOT / "en").mkdir(exist_ok=True)
(ROOT / "en/index.html").write_text(s, encoding="utf-8")
print("en/index.html aggiornato")
