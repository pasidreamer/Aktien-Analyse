import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, P)
from helpers import L, ADW, RSIW, SEAS
c = {
"ticker": "ABBN", "name": "ABB", "datum": "1.12.2026", "waehrung": "CHF", "land": "Schweiz",
"meta": "ABB Ltd · SIX Swiss Exchange: ABBN · Elektrifizierung (Schalter, Stromverteilung, Rechenzentren) und Automation (Antriebe, Prozessleittechnik) · Zürich, Schweiz",
"price": "69.22 CHF",
"pricemeta": "Schluss 1.12.2026 · 52 Wochen: 56.50 – 89.14 CHF · Allzeithoch: 89.14 CHF am 22.6.2026",
"verdict": "ABB baut Technik, mit der Strom verteilt, geschaltet und gesteuert wird, von Fabriken bis zu Rechenzentren. Das Geschäft läuft so gut wie nie: Im 3. Quartal 2026 stiegen die Aufträge um 40 % auf den Rekord von 12.1 Mrd. $, der Umsatz um 14 % auf 9.7 Mrd. $, die Marge (operatives EBITA) auf 20.8 %. Trotzdem fiel die Aktie vom Allzeithoch 89.14 CHF (22.6.2026) bis auf 63.34 CHF (25.11.), rund 29 % tiefer. Grund ist vor allem Stimmung: Die Börse zweifelt, ob der Bau-Boom bei KI-Rechenzentren anhält, dazu kommen höhere Zinsen. Qualität grün (76): starke Marge, hohe Kapitalrendite, kaum Schulden, aber teuer im Vergleich zur eigenen Geschichte. Timing orange (39): Im Tageschart fallen Hochs und Tiefs, die Käufer fehlen noch. Nächste Zahlen am 28.1.2027. Keine Anlageberatung.",
"about": "ABB entstand 1988 aus der Fusion der schwedischen ASEA und der Schweizer BBC (Brown, Boveri & Cie.). Sitz ist Zürich, die Aktie ist an der SIX (in CHF) und in Stockholm (in SEK) kotiert. ABB berichtet seine Zahlen in US-Dollar. Heute gibt es drei grosse Bereiche: <b>Electrification</b> (Schalter, Stromverteiler, Ladestationen, Technik für Gebäude und Rechenzentren), das grösste und am schnellsten wachsende Geschäft. <b>Motion</b> (Elektromotoren und Antriebe, auch für Bahnen). <b>Process Automation</b> (Leittechnik für Chemie, Energie, Bergbau und Schiffe). Die Robotik verkauft ABB an die japanische SoftBank für 5.375 Mrd. $ (angekündigt am 8.10.2025, Abschluss war für Mitte bis Ende 2026 geplant). 2026 hat ABB zudem ein Kaufangebot für die britische Ventil-Firma Rotork gemacht, rund 5.5 Mrd. $ (503 Pence pro Aktie, Abschluss bei Redaktion nicht bestätigt), und mit Mitsubishi Electric ein Gemeinschaftsunternehmen gegründet (ABB hält 51 %). Seit 1.2.2026 ist Christian Nilsson Finanzchef.",
"why": "Von April bis Juni 2026 stieg ABB von rund 62 auf 89.14 CHF. Treiber waren Rechenzentren für KI: Diese brauchen sehr viel Strom und damit Schalter, Verteiler und Kühltechnik. Im 1. Quartal kamen 32 % mehr Aufträge, im 2. Quartal 30 % mehr. Ab Juli drehte die Stimmung. Am 20.10.2026 meldete ABB sogar 40 % mehr Aufträge, die Aktie fiel an diesem Tag trotzdem um rund 5 % (zeitweise über 7 %). Laut Börsen-Zeitung kommt rund die Hälfte der Elektrifizierungs-Aufträge von Rechenzentren, und genau dort zweifeln Anleger, ob die KI-Firmen ihre riesigen Investitionen weiter bezahlen können. Dazu kamen steigende Zinsen. In der Woche bis 20.11. fiel ABB um 9.4 % auf 68.42 CHF (cash.ch), am 25.11. lag das Tief bei 63.34 CHF. Das Geschäft hat sich bisher nicht verschlechtert. Die Frage ist, ob die Aufträge aus Rechenzentren in 2027 so hoch bleiben.",
"kpis": [
 ["g","Umsatzwachstum","+14 %","3. Quartal 2026: 9.70 Mrd. $ Umsatz, auch ohne Zukäufe und Währungen (vergleichbar) +14 %. Letzte 12 Monate bis Juni 2026: 35.8 Mrd. $ (+18.6 %). Ziel 2026: Wachstum im tiefen zweistelligen Bereich."],
 ["g","Aufträge","12.1 Mrd. $","Neue Bestellungen im 3. Quartal 2026, +40 % und ein Rekord. Auf 1 $ Umsatz kamen 1.24 $ neue Aufträge (Book-to-Bill). Das heisst: Die Arbeit für die nächsten Quartale ist schon bestellt."],
 ["g","Operative Marge","17.7 %","Von 100 $ Umsatz bleiben rund 18 $ Betriebsgewinn (12 Monate, laut StockAnalysis). 2021 waren es 13.2 %. Die von ABB gemessene Marge (operatives EBITA, ohne Sondereffekte) lag im 3. Quartal bei 20.8 %, ein Rekord."],
 ["w","Gewinn pro Aktie (EPS)","2.75 $","Letzte 12 Monate bis Juni 2026. 2022 waren es 1.30 $, 2025 2.59 $. Im 3. Quartal 2026 sank der Gewinn pro Aktie aber leicht um 2 % auf 0.65 $."],
 ["g","ROIC","25.7 %","Auf 100 $ investiertes Kapital rund 26 $ Gewinn. Sehr gut und seit 2022 (16.6 %) klar gestiegen. ABB selbst nennt eine Rendite auf das eingesetzte Kapital (ROCE) von 29.9 %."],
 ["g","Free Cashflow","4.87 Mrd. $","Letzte 12 Monate bis Juni 2026, das Geld, das nach den Investitionen übrig bleibt. In den ersten 9 Monaten 2026: 3.71 Mrd. $ (+22 %). Seit 2022 jedes Jahr gestiegen."],
 ["g","Schulden","0.5 × EBITDA","Nettoschulden rund 2.0 Mrd. CHF bei einem Betriebsgewinn vor Abschreibungen (EBITDA) von 6.15 Mrd. In einem halben Jahr wären die Schulden bezahlt. Sehr solide (StockAnalysis, Stand 25.11.2026). Der geplante Rotork-Kauf (rund 5.5 Mrd. $) dürfte die Schulden erhöhen."],
 ["w","Dividende","1.4 %","0.94 CHF pro Aktie, einmal pro Jahr (Ex-Tag 23.3.2026, Zahltag 25.3.2026). Seit 2021 jedes Jahr leicht erhöht (0.80 CHF). Es fliessen rund 43 % des Gewinns in die Dividende."]
],
"revtitle": "Umsatz pro Quartal (Mrd. $)", "revunit": "Mrd. $", "epsunit": "$",
"revnote": "Alle Quartale 2026 lagen über dem Vorjahr: +18 %, +14 % und +14 %. Das 4. Quartal 2025 fehlt in der Grafik, weil wir den Wert nicht gelesen haben. Das 2. Quartal 2025 ist aus dem Wachstum zurückgerechnet (9.48 / 1.14). Für das 4. Quartal 2026 erwartet ABB ein vergleichbares Wachstum ähnlich wie im 3. Quartal.",
"marginnote": "Betriebsgewinn pro 100 $ Umsatz (laut StockAnalysis). Seit 2022 jedes Jahr gestiegen, von 12.5 % auf 17.8 %. ABB will die eigene Marge (operatives EBITA) 2026 um mindestens 2.7 Prozentpunkte verbessern.",
"finnote": "<b>Hinweis:</b> ABB berichtet in US-Dollar, die Aktie notiert an der SIX in Franken. Umsatz und FCF in Mio. $, EPS in $. KGV und ROIC laut StockAnalysis (Seite für ABBN an der SIX, umgerechnet). Der Umsatzrückgang 2024 hängt vermutlich auch damit zusammen, dass die Robotik als verkaufter Bereich herausgerechnet wurde. Letzte 12 Monate: bis Juni 2026. KGV heute: StockAnalysis 28.6 bei 65.40 CHF (25.11.2026), auf den Kurs vom 1.12. (69.22 CHF) hochgerechnet rund 30. Eigener Schnitt 2021 bis 2025: 23.1.",
"FIN": [["2021",28945,"+10.8 %","13.2 %",2.25,2510,"17.9 %","16.8"],["2022",29446,"+1.7 %","12.5 %",1.30,525,"16.6 %","22.9"],["2023",32235,"+9.5 %","15.2 %",2.01,3520,"22.8 %","21.8"],["2024",30583,"−5.1 %","16.2 %",2.12,3876,"21.7 %","25.3"],["2025",33220,"+8.6 %","17.8 %",2.59,4468,"24.2 %","28.7"],["Letzte 12 Mt.",35752,"+18.6 %","17.7 %",2.75,4872,"25.7 %","30.3"]],
"QREV": [["Q1 25",7.38],["Q2 25",8.32],["Q3 25",9.08],["Q1 26",8.73],["Q2 26",9.48],["Q3 26",9.70]],
"revdec": 2,
"MARGIN": [["2021",13.2],["2022",12.5],["2023",15.2],["2024",16.2],["2025",17.8],["12 Mt.",17.7]],
"Q": [
 ["Umsatztrend","Alle 3 Quartale 2026 über Vorjahr (+18 %, +14 %, +14 %), Jahr 2025 +8.6 %. Das 4. Quartal 2025 nicht gelesen. Aufträge +40 % deuten auf weiteres Wachstum",12,15],
 ["Wachstumstempo","Vergleichbar +14 % im 3. Quartal, Ziel 2026 tief zweistellig",8,10],
 ["Operative Marge","17.7 % (6 Pkt.), seit 2022 jedes Jahr gestiegen (6 Pkt.)",12,15],
 ["Gewinnwachstum (EPS)","2022 bis 2025 von 1.30 auf 2.59 $, rund +26 % pro Jahr. Im 3. Quartal 2026 aber −2 %",10,10],
 ["Free Cashflow","Positiv und in 4 der letzten 5 Schritte gestiegen (525 → 3'520 → 3'876 → 4'468 → 4'872 Mio. $)",10,10],
 ["ROIC","25.7 % (13 Pkt.), klar steigend seit 2022 (+1)",14,15],
 ["Schulden","Nettoschulden/EBITDA rund 0.5 (vor dem Rotork-Kauf)",9,10],
 ["Bewertung vs. eigene Historie","KGV rund 30 statt Ø 23.1 (2021 bis 2025), gut 30 % teurer. Mit dem erwarteten Gewinn (KGV 18.3) deutlich günstiger",1,15]
],
"adwnote": ADW + "Negativ in der Woche: Mitte September stand die A/D bei 1'103 (Kurs rund 80 CHF), heute bei 1'050 (Kurs 69.22 CHF). Sie fällt mit dem Kurs. Seit dem Tief vom 23.11. (1'048) dreht sie leicht nach oben.",
"rsiwnote": RSIW + "43, neutral bis schwach. Im Mai noch 80 (überkauft), Mitte Oktober 34.",
"addnote": "Die Tages-A/D fällt seit Juli stetig: Anfang Juli 58, am 1.10. 31, am 25.11. nur noch 11. Sie bestätigt den Kursrückgang. Seit dem Tief vom 25.11. steigt sie wieder leicht (heute 12.8). Eine klare Bodenbildung zeigt sie noch nicht.",
"ind": [
 ["Kurs vs. EMA 50","69.22 &lt; 71.66","69.22 &lt; 71.97","Auf beiden Zeitebenen knapp unter der mittelfristigen Linie."],
 ["Kurs vs. EMA 200","69.22 &lt; 73.49","69.22 &gt; 54.84","Im Tageschart unter der langfristigen Linie, im Wochenchart deutlich darüber."],
 ["EMA 50 vs. EMA 200","50 unter 200 (Death Cross am 17.11.2026)","50 über 200 (Golden Cross seit September 2020)","Tag im Abwärtstrend, Woche noch im Aufwärtstrend, aber die Wochen-EMA 50 fällt seit Oktober."],
 ["RSI (14)","50.3","42.9","Tag erholt sich aus 33 (25.11.). Kleine positive Divergenz: Tief 63.34 CHF tiefer als 67.32 CHF (23.10.), der RSI aber höher (33 statt 25)."],
 ["A/D","fällt seit Juli mit dem Kurs","fällt seit September mit dem Kurs","Beide Zeitebenen negativ, kurz vor dem Tief vom 25.11. leicht drehend."],
 ["Volumen","Ø 20 Tage 3.62 Mio. vs. Ø 100 Tage 2.61 Mio. Aktien","Seit dem Abverkauf wird deutlich mehr gehandelt (+39 %)."]
],
"smc": "Im Wochenchart ist ABB seit April 2025 in einer Aufwärtsstruktur: Tiefs bei 37.25 (April 2025), 52.66 (August 2025), 61.70 (März 2026) und 74.82 CHF (September 2026), Hoch bei 89.14 CHF (22.6.2026). Im Tageschart ist die Struktur seit Oktober nach unten gekippt: Am 15.10. brach der Kurs unter das Tief vom 14.9. (74.82 CHF), danach folgten tiefere Hochs (74.10 am 29.10., 71.24 am 12.11.) und tiefere Tiefs (67.32 am 23.10., 66.08 am 6.11., 63.34 am 25.11.). Das Tief vom 25.11. blieb aber über dem letzten höheren Wochentief von 61.70 CHF (31.3.2026). Diese Marke ist entscheidend. Hält sie, kann sich zwischen rund 63 und 71 CHF eine Bodenbildung (Range) formen. Bricht sie, sind die nächsten Haltestellen die Seitwärtsphase vom Dezember 2025 (57.00 bis 59.70 CHF) und die Wochen-EMA 200 (54.84 CHF). Die Hälfte des Anstiegs von 37.25 auf 89.14 CHF liegt bei 63.20 CHF: Der Kurs steht knapp über dem günstigen Bereich (Discount).",
"zones": [
 ["r","78.90–83.70 $","Widerstand: Tief vom 1.10. (78.90 CHF) und Hoch vom 23.9. (83.72 CHF). Darüber das Allzeithoch 89.14 CHF."],
 ["r","71.20–74.10 $","Widerstand: Hochs vom 12.11. (71.24) und 29.10. (74.10 CHF), dazu Tages-EMA 50 (71.66) und EMA 200 (73.49 CHF)."],
 ["t","71.24 $","<b>Trigger:</b> Tagesschluss über 71.24 CHF (letztes tieferes Hoch vom 12.11.). Stärker wäre ein Schluss über 74.10 CHF, am besten mit steigender Tages-A/D."],
 ["s","61.50–63.40 $","<b>Kaufzone 1:</b> Tief vom 25.11. (63.34 CHF), Tiefs vom März 2026 (61.52 und 61.70 CHF, letztes höheres Wochentief) und Mitte des Anstiegs seit April 2025 (63.20 CHF)."],
 ["s","54.80–57.00 $","<b>Kaufzone 2:</b> Wochen-EMA 200 (54.84 CHF), Unterkante der Seitwärtsphase vom Dezember 2025 (57.00 CHF) und 52-Wochen-Tief (56.50 CHF)."],
 ["r","54.80 $","Abbruch: Wochenschluss unter 54.80 CHF, also unter der Wochen-EMA 200. Ein erstes Warnzeichen ist schon ein Wochenschluss unter 61.50 CHF."]
],
"smart": [
 "<b>Insider:</b> Käufe oder Verkäufe der Geschäftsleitung haben wir für diese Analyse nicht geprüft (Daten fehlen).",
 "<b>Rückkäufe:</b> Programm über bis zu 2.0 Mrd. $ seit Anfang Februar 2026, rund 1.2 % des Börsenwerts pro Jahr. Die Zahl der Aktien sank in einem Jahr um 0.9 % (StockAnalysis).",
 "<b>Analysten:</b> 26 Analysten, Urteil im Schnitt «Halten», Kursziel 82.26 CHF (StockAnalysis, 25.11.2026). Laut AWP-Konsens 3-mal Kaufen, 19-mal Halten, 1-mal Verkaufen, Ziel 80.82 CHF. Vontobel: 82 CHF (cash.ch, November 2026).",
 "<b>Branchenvergleich der App</b> (Notierung Stockholm, ABB.ST): Note 2.8 von 5, Qualität 59, Timing 41. Der faire Wert der App liegt rund 23 % unter dem Kurs, Unsicherheit hoch."
],
"seasnote": SEAS + "Daten seit 1999. Stark sind November (+3.1 %, 70 % positive Jahre), März (+2.7 %, 61 %) und Dezember (+2.0 %, 61 %). Januar ist neutral (+0.5 %, 52 %), Februar schwach (−0.7 %, 41 %).",
"T": [
 ["Trend Woche (EMA 50/200)","Kurs unter EMA 50 (71.97), klar über EMA 200 (54.84), EMA 50 über 200 aber fallend: Rücksetzer im Aufwärtstrend",12,20],
 ["Trend Tag (EMA 50/200)","Kurs unter beiden, Death Cross am 17.11. Abstand zu den EMAs aber klein (3 bis 6 %)",2,10],
 ["Struktur (SMC)","Tiefere Hochs und tiefere Tiefs im Tageschart seit Oktober. Das letzte höhere Wochentief (61.70) hält noch",4,20],
 ["RSI Tag/Woche","Tag: kleine positive Divergenz (tieferes Tief, höherer RSI) und Erholung von 33 auf 50. Woche 43 ohne Signal",11,15],
 ["A/D Tag/Woche","Beide fallen mit dem Kurs, erst seit 25.11. leicht drehend",4,20],
 ["Smart Money","Start 3. Rückkauf rund 1.2 % (unter 2 %), Insider nicht geprüft",3,10],
 ["Saisonalität","Dezember 61 %, Januar 52 %, Februar 41 % positive Jahre",3,5]
],
"pro": [
 "Rekord-Aufträge: 12.1 Mrd. $ im 3. Quartal 2026 (+40 %), Book-to-Bill 1.24. Das sichert Umsatz für die nächsten Quartale.",
 "Marge auf Rekord (operatives EBITA 20.8 %) und seit Jahren steigend. Kapitalrendite (ROIC) 25.7 %.",
 "Starker und wachsender Free Cashflow (4.87 Mrd. $ in 12 Monaten), kaum Schulden (0.5 × EBITDA).",
 "Rechenzentren und Stromnetze sind ein langfristiger Treiber, nicht nur KI: auch Elektroautos, Wärmepumpen und Industrie brauchen mehr Strom.",
 "Rund 29 % unter dem Allzeithoch, obwohl sich die Zahlen nicht verschlechtert haben. Analysten-Kursziel rund 82 CHF."
],
"con": [
 "Rund die Hälfte der Elektrifizierungs-Aufträge kommt laut Analysten von Rechenzentren. Kürzen die KI-Firmen ihre Investitionen, trifft das ABB direkt.",
 "Teuer im Vergleich zur eigenen Geschichte: KGV rund 30 statt Ø 23. Der faire Wert der App liegt deutlich unter dem Kurs.",
 "Der Gewinn pro Aktie sank im 3. Quartal 2026 leicht (−2 %), obwohl der Umsatz um 14 % stieg.",
 "Grosse Umbauten gleichzeitig: Verkauf der Robotik an SoftBank, geplanter Kauf von Rotork (rund 5.5 Mrd. $), Gemeinschaftsfirma mit Mitsubishi Electric. Das bringt Risiken bei der Umsetzung und mehr Schulden.",
 "Dollar-Zahlen, Franken-Kurs: Ein schwacher Dollar drückt den Gewinn in Franken. Tagesstruktur und A/D zeigen noch Abwärtstrend."
],
"todo": [
 ["t","Beobachten","Alarm bei 63.40 CHF (Kaufzone 1), 61.50 CHF (Warnmarke) und 71.24 CHF (Trigger)."],
 ["s","Timing grün","Rücksetzer in 61.50 bis 63.40 CHF, der hält und mit steigender Tages-A/D dreht. Oder Tagesschluss über 71.24 CHF. Fundamental am 28.1.2027: Aufträge weiter über dem Umsatz (Book-to-Bill über 1) und keine Abschwächung bei Rechenzentren."],
 ["r","Abbruch","Wochenschluss unter 54.80 CHF (Warnung schon unter 61.50 CHF)."],
 ["","Nächste Zahlen","4. Quartal und Jahr 2026: 28.1.2027 (laut StockAnalysis), üblicherweise vor Börsenbeginn. Dort kommt auch der Dividendenvorschlag für die Generalversammlung im März 2027."]
],
"bands": [{"from":78.9,"to":83.7,"type":"res"},{"from":71.2,"to":74.1,"type":"res"},{"from":61.5,"to":63.4,"type":"sup"},{"from":54.8,"to":57.0,"type":"sup"}],
"refs": [{"v":71.24,"label":"Trigger 71.24"}],
"sources": L("https://www.abb.com/global/en/news/139696/q3-2026-results","ABB: Zahlen 3. Quartal 2026 (20.10.2026)") + ", " + L("https://new.abb.com/news/detail/135137/q1-2026-results","ABB: Zahlen 1. Quartal 2026 (22.4.2026)") + ", " + L("https://www.boerse-express.com/news/articles/abb-aktie-rotork-uebernahme-fuer-55-milliarden-dollar-930596","Börse Express: 2. Quartal und Rotork-Kauf") + ", " + L("https://new.abb.com/news/detail/129685/abb-to-divest-robotics-division-to-softbank-group","ABB: Verkauf der Robotik an SoftBank (8.10.2025)") + ", " + L("https://www.boersen-zeitung.de/unternehmen-branchen/ki-aengste-erfassen-auch-abb-aktionaere","Börsen-Zeitung: KI-Ängste erfassen ABB-Aktionäre") + ", " + L("https://www.cash.ch/news/top-news/schweizer-aktie-der-woche-ehemaliger-smi-spitzenreiter-fallt-immer-tiefer-979173","cash.ch: Aktie der Woche (November 2026)") + ", " + L("https://stockanalysis.com/quote/swx/ABBN/financials/","StockAnalysis.com (ABBN)") + " (Finanzen, Kennzahlen, Statistik, Stand 25.11.2026), " + L("https://new.abb.com/news/de/detail/134229/aktionare-von-abb-genehmigen-alle-antrage-an-die-generalversammlung-2026","ABB: Generalversammlung 2026 (Dividende)") + ", " + L("https://stockevents.app/en/stock/ABBN.SW/dividends","Stockevents: Dividendenverlauf") + ". Branchenvergleich der App (ABB.ST, Stockholm): Note 2.8 von 5, fairer Wert rund 23 % unter dem Kurs, Unsicherheit hoch. Ampeln der App für alle Firmen (1.12.2026): Qualität 59, Timing 41."
}
# Währung CHF: Zonen-Texte mit CHF statt $
c["zones"] = [[z[0], z[1].replace(" $", " CHF"), z[2]] for z in c["zones"]]
if __name__ == "__main__":
    json.dump(c, open(os.path.join(P, "config", "ABBN.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", sum(r[2] for r in c["Q"]), sum(r[2] for r in c["T"]))
