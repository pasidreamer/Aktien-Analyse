import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, P)
from helpers import L, ADW, RSIW, SEAS
c = {
"ticker": "RIO", "name": "Rio Tinto", "datum": "02.12.2026", "waehrung": "USD", "land": "Grossbritannien",
"meta": "Rio Tinto plc · NYSE: RIO (ADR, 1 ADR = 1 Aktie) · auch London RIO.L (in Pence) · Bergbau: Eisenerz, Aluminium, Kupfer, Lithium · London und Melbourne",
"price": "78.62 $",
"pricemeta": "Schluss 2.12.2026 · 52 Wochen: 71.57 – 112.58 $ · Allzeithoch 112.58 $ am 13.5.2026 · Börsenwert rund 134 Mrd. $",
"verdict": "Rio Tinto ist einer der grössten Bergbaukonzerne der Welt. Das erste Halbjahr 2026 war stark: Gewinn pro Aktie (bereinigt) +42 %, Free Cashflow +75 %, Dividende +43 %. Trotzdem fiel die Aktie vom Allzeithoch 112.58 $ (13.5.2026) bis auf 72.13 $ (25.11.2026), rund 36 %. Der Grund ist vor allem der Eisenerzpreis: Er fiel von rund 112 $ pro Tonne im Mai auf rund 90 $ im Oktober, ein Dreijahrestief. Dazu drückt China als grösster Käufer auf die Preise. Qualität gelb (56): solide Bilanz und hohe Dividende, aber die Firma ist stark vom Rohstoffzyklus abhängig, Marge und Free Cashflow sinken seit 2021. Timing orange (42): Der Abwärtstrend ist intakt, erste Bodenzeichen (RSI-Divergenz, Erholung seit dem 25.11.) gibt es. Ein Tagesschluss über 87 $ wäre die erste Bestätigung.",
"about": "Rio Tinto holt Rohstoffe aus dem Boden und verkauft sie an Industrie und Stahlwerke. Umsatz der letzten 12 Monate 61.8 Mrd. $. Davon Eisenerz rund 49 % (30.5 Mrd. $, vor allem aus der Pilbara in Westaustralien, Hauptkunde China), Aluminium und Lithium rund 30 % (18.7 Mrd. $), Kupfer rund 26 % (16.1 Mrd. $, Minen Oyu Tolgoi in der Mongolei und Kennecott in den USA). Die Anteile summieren sich wegen interner Verrechnungen auf über 100 %. Wichtig für Anfänger: Rio Tinto besteht aus zwei Firmen mit gleichen Rechten, Rio Tinto plc in London und Rio Tinto Limited in Australien. Die US-Aktie RIO ist ein Hinterlegungsschein (ADR) auf die Londoner plc-Aktie, 1 ADR entspricht 1 Aktie. Bei Saxo ist meist auch die Londoner Aktie RIO.L handelbar, sie notiert in Pence. Neu sind die Eisenerzmine Simandou in Guinea (erste Verkäufe im April 2026) und das Lithiumgeschäft (Kauf von Arcadium Lithium, abgeschlossen im März 2025).",
"why": "Anfang 2026 stieg die Aktie stark, getragen von hohen Preisen für Kupfer und Aluminium. Im Januar 2026 verhandelte Rio Tinto mit Glencore über einen Zusammenschluss zum grössten Bergbaukonzern der Welt. Am 5.2.2026 brach Rio die Gespräche ab, weil man sich beim Preis nicht einig wurde. Die US-Aktie fiel am Tag danach um 5.5 %. Am 13.5.2026 erreichte die Aktie das Allzeithoch von 112.58 $. Danach fiel der Eisenerzpreis von rund 112 $ auf rund 90 $ pro Tonne (Stand 22.10.2026, Dreijahrestief). Gründe laut Motley Fool: schwache Stahlnachfrage in China, mehr Angebot und die staatliche chinesische Einkaufsgesellschaft CMRG, die Stahlwerke anweist, weniger Erz von den grossen Minenfirmen abzunehmen, um tiefere Preise durchzusetzen. Am 29.7.2026 meldete Rio sehr gute Halbjahreszahlen, am 14.10.2026 einen soliden Produktionsbericht (Eisenerzverkäufe +3 %, Kupfer aus Oyu Tolgoi +27 %). Im November folgte ein breiter Ausverkauf bei Minenaktien (am 18.11. −4.4 %). Dazu kamen eine Zahlung von 250 Mio. $ für alte Umweltschäden der Panguna-Mine in Bougainville (16.11.). Am 30.11.2026 stufte UBS die Aktie auf «Kaufen» hoch, seit dem Tief vom 25.11. erholt sich der Kurs um rund 9 %.",
"kpis": [
 ["w","Umsatzwachstum","+7.2 %","Letzte 12 Monate (bis Juni 2026). Im 1. Halbjahr 2026 +15.5 %, 2023 und 2024 aber leicht rückläufig. Der Umsatz hängt fast nur an den Rohstoffpreisen, nicht an der Firma allein."],
 ["w","Operative Marge","26.7 %","Von 100 $ Umsatz bleiben knapp 27 $ Betriebsgewinn. Gut für Bergbau, aber 2021 waren es 46 %. Seit dem Rohstoffboom fällt die Marge."],
 ["g","Gewinn pro Aktie (EPS)","7.38 $","Letzte 12 Monate laut StockAnalysis (2025: 6.08 $). Im 1. Halbjahr 2026 bereinigt 4.21 $ (+42 %). Aber: 2021 waren es 12.96 $. Der Gewinn schwankt stark mit den Preisen."],
 ["w","ROIC","15.4 %","Auf 100 $ investiertes Kapital verdient Rio gut 15 $. Ordentlich, aber seit 2021 (40 %) klar gesunken, weil die Firma viel in neue Minen investiert."],
 ["g","Nettoschulden / EBITDA","0.58","Die Schulden nach Abzug des Bargelds (13.3 Mrd. $) wären in gut einem halben Jahr aus dem Betriebsgewinn vor Abschreibungen bezahlt. Gesund, auch wenn die Schulden seit dem Arcadium-Kauf 2025 höher sind."],
 ["w","Free Cashflow","5.5 Mrd. $","Geld, das nach den Investitionen übrig bleibt (letzte 12 Monate). 2021 waren es 18.0 Mrd. $, 2025 nur 4.5 Mrd. $. Grund: Investitionen von rund 13.5 Mrd. $ pro Jahr in Simandou, Kupfer und Lithium."],
 ["w","KGV","10.8","Du zahlst knapp 11 Jahresgewinne. Eigener Schnitt 2021 bis 2025: rund 10.0. Achtung Zyklus: Bei Rohstofffirmen ist das KGV im Boom tief (Gewinn hoch) und kann täuschen. 2021 lag es bei 5.2, kurz bevor der Gewinn halbiert wurde."],
 ["g","Dividende","5.9 %","4.61 $ in 12 Monaten, 2× pro Jahr (Ex-Tag ADR März und August, Zahltag April und September). Rio zahlt 50 bis 60 % des bereinigten Gewinns aus, die Dividende schwankt also. Zwischendividende 2026: 2.11 $ (+43 %). In USD, Grossbritannien zieht keine Quellensteuer ab."]
],
"revtitle": "Umsatz pro Halbjahr (Mio. $)", "revunit": "Mio. $", "epsunit": "$",
"revnote": "Rio Tinto berichtet halbjährlich. 3 der letzten 4 Halbjahre über dem Vorjahr: −1.9 % (H2 24), +0.3 % (H1 25), +14.6 % (H2 25), +15.5 % (H1 26). Das Wachstum beschleunigt sich, kommt aber vor allem von höheren Kupfer- und Aluminiumpreisen.",
"marginnote": "Operative Marge pro Jahr laut StockAnalysis. Seit dem Rohstoffboom 2021 klar gesunken, seit 2023 etwa stabil bei 25 bis 28 %.",
"finnote": "Zahlen laut StockAnalysis (Stand 2.12.2026). Rio Tinto zeigt selbst den «bereinigten Gewinn» (underlying earnings), der Sondereffekte weglässt: 1. Halbjahr 2026 6.85 Mrd. $ bzw. 4.21 $ pro Aktie. KGV zum Jahresende, letzte Zeile mit dem Kurs vom 2.12.2026. Free Cashflow nach Investitionen.",
"FIN": [["2021",63495,"+42.3 %","46.4 %",12.96,17961,"40.1 %","5.2"],["2022",55554,"−12.5 %","32.6 %",7.60,9384,"22.8 %","9.4"],["2023",54041,"−2.7 %","27.7 %",6.17,8074,"18.5 %","12.7"],["2024",53658,"−0.7 %","26.1 %",7.07,5978,"16.8 %","8.7"],["2025",57638,"+7.4 %","25.2 %",6.08,4497,"14.1 %","13.8"],["Letzte 12 Mt.",61793,"+7.2 %","26.7 %",7.38,5533,"15.4 %","10.8"]],
"QREV": [["H2 22",25779],["H1 23",26667],["H2 23",27374],["H1 24",26802],["H2 24",26856],["H1 25",26873],["H2 25",30765],["H1 26",31028]],
"revdec": 0,
"MARGIN": [["2021",46.4],["2022",32.6],["2023",27.7],["2024",26.1],["2025",25.2],["12 Mt.",26.7]],
"Q": [
 ["Umsatztrend","3 von 4 Halbjahren über Vorjahr (Beschleunigung, aber preisgetrieben)",8,15],
 ["Wachstumstempo","+7.2 % in 12 Monaten, 2025 +7.4 %",6,10],
 ["Operative Marge","26.7 % (9 Pkt.), über 5 Jahre fallend von 46 % (0 Pkt.)",9,15],
 ["Gewinnwachstum (EPS)","Aktuell stark (Halbjahr bereinigt +42 %), 3-Jahres-Schnitt aber negativ: Mittelwert",5,10],
 ["Free Cashflow","Positiv, aber von 18.0 Mrd. $ (2021) auf 5.5 Mrd. $ gesunken",3,10],
 ["ROIC","15.4 % (10 Pkt.), fallender Trend seit 2021 (−1)",9,15],
 ["Schulden","Nettoschulden/EBITDA 0.58",9,10],
 ["Bewertung vs. eigene Historie","KGV 10.8 statt Ø 10.0, im Bereich ±10 % (zyklisch, mit Vorsicht)",7,15]
],
"adwnote": ADW + "Negativ: Höchststand 300.3 in der Woche vom 16.8.2026, heute 239.4. Die A/D fiel mit dem Kurs, in den letzten zwei Wochen stieg sie leicht (229.8 → 239.4). Grosse Käufe sind noch nicht zu sehen.",
"rsiwnote": RSIW + "Am 16.11.2026 bei 30 (überverkauft), heute 38: dreht nach oben, aber noch schwach.",
"addnote": "Negativ: Ende Oktober lag die Tages-A/D bei 40.7, am 24.11. nur noch bei 18.5. In der Erholung seither stieg sie kaum (22.5). Käufer steigen noch zögerlich ein.",
"ind": [
 ["Kurs vs. EMA 50","78.6 &lt; 84.6","78.6 &lt; 88.1","Kurs unter der mittelfristigen Linie in beiden Charts."],
 ["Kurs vs. EMA 200","78.6 &lt; 89.7","78.6 &gt; 75.7","Im Tageschart klar darunter, im Wochenchart knapp darüber."],
 ["EMA 50 vs. EMA 200","50 unter 200 (seit 3.11.2026)","50 über 200 (seit Dezember 2025)","Tag: Abwärtssignal. Woche: langfristiger Aufwärtstrend knapp intakt."],
 ["RSI (14)","44.7","38.1","Tag: Erholung aus dem überverkauften Bereich (20.11.: 22.7). Woche: schwach."],
 ["A/D","fällt seit Oktober, leichte Erholung","fällt seit August","Auf beiden Zeitebenen eher Verkäufe."],
 ["Volumen","Ø 20 Tage 2.84 Mio. vs. Ø 100 Tage 2.50 Mio. Aktien","Erhöhter Handel im Ausverkauf."]
],
"smc": "Im Wochenchart: Vom Allzeithoch 112.58 $ (13.5.2026) fiel Rio mit tieferen Hochs (106.84 $ am 25.8., 87.00 $ am 9.11.) und tieferen Tiefs (86.72 $ am 8.7., 81.21 $ am 29.10., 72.13 $ am 25.11.). Das ist eine klare Abwärtsstruktur. Der Kurs hat dabei das Tief vom März 2026 (82.35 $) gebrochen. Im Tief vom 25.11. lief er bis an das alte Hoch vom Oktober 2025 (73.76 $) und knapp unter die Wochen-EMA 200 (75.66 $). Dort hielt er: Seither stieg der Kurs auf 78.62 $. Im Tages-RSI gibt es eine bullische Divergenz: Am 23.10. lag der RSI bei 20.4 (Kurs 83.42 $), am 20.11. bei 22.7, obwohl der Kurs mit 72.73 $ deutlich tiefer stand. Ein Tagesschluss über 87 $ (letztes tieferes Hoch vom 9.11.) wäre ein Change of Character nach oben.",
"zones": [
 ["r","94–98 $","Widerstand: Hochs von Ende September und Anfang Oktober 2026 (94.27 bis 97.00 $)."],
 ["r","81–87 $","Widerstand: gebrochenes Tief vom 29.10. (81.21 $) und März-Tief (82.35 $), darüber die Hochs vom 28.10. (85.94 $) und 9.11. (87.00 $). Tages-EMA 50 bei 84.6 $."],
 ["t","87 $","<b>Trigger:</b> Tagesschluss über 87 $ (Hoch vom 9.11.). Bestätigung über die Tages-EMA 200 (rund 90 $)."],
 ["s","72–75.7 $","<b>Kaufzone 1:</b> Tief vom 25.11. (72.13 $), altes Hoch vom Oktober 2025 (73.76 $) und Wochen-EMA 200 (75.66 $)."],
 ["s","62.8–64.8 $","<b>Kaufzone 2:</b> alte Hochs von Februar, Mai und Juli 2025 (62.80 bis 64.76 $)."],
 ["r","71.5 $","Abbruch: Wochenschluss unter 71.5 $. Dann wäre das 52-Wochen-Tief gebrochen und der Weg Richtung Kaufzone 2 offen."]
],
"smart": [
 "<b>Rio Tinto selbst:</b> Keine Rückkäufe. Die Aktienzahl stieg in einem Jahr leicht (+0.2 %). Grund laut Market Index: Der chinesische Staatskonzern Chinalco hält rund 14.5 % der Londoner Aktien, ein Abkommen schränkt Rückkäufe ein. Rio gibt Geld lieber über die Dividende zurück.",
 "<b>Insider:</b> Kleine Käufe, keine grossen Verkäufe. Verwaltungsrat Ben Wyatt kaufte 2026 dreimal (9.6., 30.7., 17.9.) je 200 bis 300 Aktien in Australien, zuletzt für rund 33'000 AUD. Verwaltungsrätin Jennifer Nason kaufte am 24.9. 47 ADR zu 94.74 $. Die übrigen Meldungen sind kleine Sparpläne oder Steuerverkäufe (Hargreaves Lansdown). Insider halten nur 0.01 % der Aktien.",
 "<b>Analysten:</b> Eher positiv. StockAnalysis: 10 Analysten, Konsens «Kaufen», Kursziel im Schnitt 105.29 $. UBS stufte am 30.11.2026 von «Neutral» auf «Kaufen» hoch, Ziel 7'000 Pence in London (vorher 7'300), weil das Chance-Risiko-Verhältnis nach dem Ausverkauf besser sei. In Australien laut Motley Fool (22.10.) etwa die Hälfte Kaufen, die andere Hälfte Halten oder Verkaufen."
],
"seasnote": SEAS + "Seit 1990. Dezember im Schnitt +3.6 % (66 % positive Jahre), Januar +1.2 % (50 %), Februar +1.8 % (64 %). Schwächster Monat Juli (−3.2 %, 35 %).",
"T": [
 ["Trend Woche (EMA 50/200)","Kurs knapp über EMA 200, unter EMA 50 (Rücksetzer im Aufwärtstrend)",12,20],
 ["Trend Tag (EMA 50/200)","Kurs unter beiden, EMA 50 unter 200 seit 3.11.",1,10],
 ["Struktur (SMC)","Tiefere Hochs und tiefere Tiefs, erste Erholung ab 72.13 $ ohne Bruch",3,20],
 ["RSI Tag/Woche","Bullische Divergenz im Tag, RSI dreht aus dem überverkauften Bereich, Woche schwach",12,15],
 ["A/D Tag/Woche","Beide fallen mit dem Kurs, Woche zuletzt leicht steigend",4,20],
 ["Smart Money","Start 3, kleine freie Insider-Käufe (+3 statt +4, weil sehr klein), keine Rückkäufe",6,10],
 ["Saisonalität","Dezember bis Februar positiv, Trefferquote 50 bis 66 %",4,5]
],
"pro": [
 "Starkes 1. Halbjahr 2026: bereinigter Gewinn +43 %, Free Cashflow +75 %, Rendite auf das eingesetzte Kapital 17 %.",
 "Wachstum aus neuen Projekten: Simandou (Ziel 60 Mio. Tonnen pro Jahr bis 2. Halbjahr 2028), Kupfer aus Oyu Tolgoi (+29 % in 9 Monaten), Lithium bis rund 200'000 Tonnen bis 2028.",
 "Solide Bilanz (Nettoschulden/EBITDA 0.58) und hohe Dividende (5.9 %), ohne britische Quellensteuer.",
 "Kosten sinken: Sparprogramm mit 1.8 Mrd. $ pro Jahr bis Ende 2026, dazu 5 bis 10 Mrd. $ Geld aus Verkäufen von Randgeschäften.",
 "Bodenzeichen im Chart: RSI-Divergenz, Halt am alten Hoch und an der Wochen-EMA 200, UBS-Hochstufung."
],
"con": [
 "Fast die Hälfte des Umsatzes ist Eisenerz, der Preis ist auf ein Dreijahrestief gefallen und hängt an China.",
 "China drückt über die staatliche Einkaufsgesellschaft CMRG aktiv auf die Preise.",
 "Zyklisch: Marge (46 % → 27 %), ROIC (40 % → 15 %) und Free Cashflow (18.0 → 5.5 Mrd. $) sind seit 2021 klar gesunken. Ein tiefes KGV kann im Abschwung trügen.",
 "Hohe Investitionen (rund 13.5 Mrd. $ pro Jahr) und Lithium mit unsicheren Preisen (Produktion 2026 am unteren Ende der Prognose).",
 "Abwärtsstruktur intakt, A/D fällt auf beiden Zeitebenen, keine Rückkäufe wegen Chinalco."
],
"todo": [
 ["t","Beobachten","Alarm bei 87 $ (Trigger) und bei 75.7 $ (oberes Ende Kaufzone 1)."],
 ["s","Timing grün","Tagesschluss über 87 $ mit steigender A/D, danach über die Tages-EMA 200 (rund 90 $). Fundamental: Eisenerzpreis stabilisiert sich über 90 $, Simandou wächst nach Plan."],
 ["r","Abbruch","Wochenschluss unter 71.5 $. Dann Kaufzone 2 (62.8–64.8 $) beobachten."],
 ["","Nächste Zahlen","Produktionsbericht 4. Quartal voraussichtlich Mitte bis Ende Januar 2027, Jahreszahlen 2026 voraussichtlich Mitte bis Ende Februar 2027 (2026: 21.1. und 19.2.). Genaue Termine noch nicht veröffentlicht."]
],
"bands": [{"from":94,"to":98,"type":"res"},{"from":81,"to":87,"type":"res"},{"from":72,"to":75.7,"type":"sup"},{"from":62.8,"to":64.8,"type":"sup"}],
"refs": [{"v":87,"label":"Trigger 87"}],
"sources": L("https://stockanalysis.com/stocks/rio/financials/","StockAnalysis.com") + " (Finanzen, Kennzahlen, Statistik, Dividende, Stand 2.12.2026), " + L("https://www.riotinto.com/en/news/releases/2026/rio-tinto-step-change-in-performance-delivering-higher-shareholder-returns","Rio Tinto Halbjahr 2026") + ", " + L("https://www.riotinto.com/en/news/releases/2026/rio-tinto-releases-third-quarter-2026-production-results","Rio Tinto Produktion Q3 2026") + ", " + L("https://www.investegate.co.uk/announcement/rns/rio-tinto--rio/2026-key-dates/9342331","Rio Tinto Termine 2026") + ", " + L("https://riotinto.com/invest/shareholder-information/shareholder-contacts","ADR-Verhältnis") + ", " + L("https://www.fool.com.au/2026/10/22/why-have-rio-tinto-shares-lost-23-since-june/","Motley Fool: Eisenerz") + ", " + L("https://www.tradingkey.com/news/market-movers/262311415-market-movers-rio-20261118","TradingKey 18.11.2026") + ", " + L("https://www.marketindex.com.au/news/rio-tinto-and-glencore-walk-away-why-glen-tinto-failed-for-a-fourth-time","Market Index: Glencore") + ", " + L("https://www.tipranks.com/news/the-fly/rio-tinto-upgraded-to-buy-from-neutral-at-ubs-thefly-news","UBS-Hochstufung") + ", " + L("https://www.hl.co.uk/shares/shares-search-results/r/rio-tinto-plc-ordinary-10p/director-deals","Insider") + "."
}
if __name__ == "__main__":
    json.dump(c, open(os.path.join(P, "config", "RIO.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", sum(r[2] for r in c["Q"]), sum(r[2] for r in c["T"]))
