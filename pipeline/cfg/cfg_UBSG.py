import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, P)
from helpers import L, ADW, RSIW, SEAS
c = {
"ticker": "UBSG", "name": "UBS Group", "datum": "02.12.2026", "waehrung": "CHF", "land": "Schweiz",
"meta": "UBS Group AG · SIX Swiss Exchange: UBSG (in New York: UBS) · Vermögensverwaltung, Schweizer Bank, Investment Bank · Zürich und Basel, Schweiz",
"price": "38.63 CHF",
"pricemeta": "Schluss 2.12.2026 · 52 Wochen: 28.25 – 45.04 CHF · Allzeithoch seit der CS-Übernahme 45.04 CHF am 8.9.2026 · Börsenwert rund 117 Mrd. CHF",
"verdict": "UBS ist die grösste Vermögensverwalterin der Welt und die einzige Schweizer Grossbank. Das Geschäft läuft gut: Umsatz in 12 Monaten +12.7 %, Gewinn pro Aktie 3.02 $ (2025: 2.36 $), Rendite auf das harte Kernkapital 14.8 % im 3. Quartal. Die Integration der Credit Suisse ist fast fertig. Trotzdem liegt die Aktie 14 % unter dem Hoch vom 8.9.2026. Grund ist vor allem die Politik: Ständerat und Nationalratskommission wollen, dass UBS ihre Auslandstöchter zu 90 % mit hartem Eigenkapital unterlegt. Das kostet laut UBS rund 16 Mrd. $ zusätzliches Kapital und bremst Rückkäufe. Am 16.12.2026 entscheidet der Nationalrat. Qualität hellgrün (60): gutes Geschäft, aber bei einer Bank sind Free Cashflow und Schulden kaum messbar, und die Bewertung liegt über dem eigenen Schnitt. Timing gelb (52): Abwärtsstruktur seit September, aber ein Doppelboden bei 36.7 CHF und eine bullische RSI-Divergenz. Ein Tagesschluss über 39.6 CHF wäre das erste Zeichen für eine Wende.",
"about": "UBS verdient auf vier Arten. Global Wealth Management (rund die Hälfte des Umsatzes): Vermögensverwaltung für reiche Privatkunden in Amerika, Asien, Europa und der Schweiz. Personal & Corporate Banking (rund 17 %): die Schweizer Bank für Private und Firmen, mit Hypotheken, Konten und Krediten. Asset Management (rund 6 %): Fonds und ETFs. Investment Bank (rund 25 %): Handel mit Aktien und Anleihen für grosse Kunden und Beratung bei Firmenkäufen. Dazu kommt «Non-Core and Legacy»: der Abbau der Altlasten aus der Credit Suisse. UBS verwaltet rund 7.3 Billionen $ Kundenvermögen (Ende September 2026). Wichtig für Anfänger: Bei einer Bank sind Free Cashflow und Nettoschulden kaum aussagekräftig, weil Kundengelder und Kredite das Rohmaterial des Geschäfts sind. Wichtiger sind die Rendite auf das Eigenkapital (UBS misst sie am harten Kernkapital, RoCET1), das harte Kernkapital selbst (CET1-Quote), das Kosten-Ertrags-Verhältnis und das Neugeld.",
"why": "Im März 2023 musste UBS die Credit Suisse in einer Notrettung übernehmen. Seither spart UBS Kosten (bis Ende 2026 rund 13.7 Mrd. $ brutto) und schaltet die alten CS-Systeme ab. Die Aktie stieg vom Zollschock-Tief (rund 20.7 CHF im April 2025) auf 45.04 CHF am 8.9.2026. Danach fiel sie: Am 23.9.2026 entschied der Ständerat mit 29 zu 16 Stimmen, dass UBS ihre Auslandstöchter künftig zu 90 % mit hartem Eigenkapital unterlegen muss (heute 45 %). Laut UBS braucht sie dafür rund 16 Mrd. $ mehr Kapital. Bis zum 24.9. fiel der Kurs auf 38.54 CHF. Am 28.10. meldete UBS solide Zahlen zum 3. Quartal (Reingewinn 2.69 Mrd. $, knapp unter den erwarteten 2.71 Mrd. $). Am 4.11. stieg die Aktie um 4.6 %, weil eine mildere Bewertungsmethode (Equity-Methode) im Gespräch war. Vom 17. bis 20.11. fiel sie in vier Tagen um 8.5 % auf 36.97 CHF. Eine eigene Firmenmeldung dazu habe ich nicht gefunden. Am 24.11. bestätigte die Wirtschaftskommission des Nationalrats (WAK-N) die 90 % knapp mit 13 zu 12 Stimmen. Seit dem Tief von 36.66 CHF (23.11.) erholte sich der Kurs auf 38.63 CHF.",
"kpis": [
 ["g","Umsatzwachstum","+12.7 %","Letzte 12 Monate bis September 2026 (StockAnalysis). Alle 4 letzten Quartale über dem Vorjahr. UBS selbst nennt für das 3. Quartal +10 % bereinigt, in den Kerngeschäften aber nur +3 %."],
 ["w","Vorsteuermarge","23.3 %","Von 100 $ Umsatz bleiben 23 $ Gewinn vor Steuern (letzte 12 Monate). Besser als 2024 (14.2 %) und 2025 (17.9 %), weil die CS-Kosten wegfallen. Vor der Übernahme (2022) waren es 28 %."],
 ["g","Gewinn pro Aktie (EPS)","3.02 $","Letzte 12 Monate. 2025 waren es 2.36 $ (+55 % zu 2024). Im 3. Quartal 2026 0.85 $ (Vorjahr 0.76 $)."],
 ["w","Rendite auf hartes Kernkapital (RoCET1)","14.8 %","Auf 100 $ hartes Kernkapital verdiente UBS im 3. Quartal knapp 15 $ pro Jahr. Ziel für 2026: rund 15 %. Bei Banken ersetzt diese Zahl den ROIC. Die klassische Eigenkapitalrendite (ROE) liegt mit 10.9 % tiefer, weil sie das ganze Eigenkapital zählt."],
 ["g","Kernkapital (CET1)","14.7 %","Das harte Eigenkapital im Verhältnis zu den Risiken (Ende September 2026). Über dem eigenen Ziel von rund 14 %. Achtung: Die neuen Schweizer Regeln würden rund 16 Mrd. $ zusätzlich binden."],
 ["w","Kosten-Ertrags-Verhältnis","67.6 %","Von 100 $ Ertrag gehen 68 $ für Kosten weg (letzte 12 Monate, selbst gerechnet aus StockAnalysis). 2025 waren es 71 %. Je tiefer, desto effizienter. Die CS-Integration drückt die Zahl nach unten."],
 ["w","KGV","15.3","Du zahlst gut 15 Jahresgewinne. Eigener Schnitt 2021, 2022, 2024 und 2025: 13.6 (2023 ohne Aussagekraft wegen des CS-Sondergewinns). Für 2027 erwarten Analysten ein KGV von 10.9. Kurs-Buchwert-Verhältnis (KBV) 1.56: Du zahlst das 1.6-Fache des Eigenkapitals, 2021 bis 2024 waren es nur 1.0 bis 1.2."],
 ["g","Dividende","2.2 %","1.10 $ pro Aktie für 2025 (+22 %), einmal pro Jahr im April, ausbezahlt in Franken (2026: 0.857 CHF). Die Hälfte kommt aus Kapitaleinlagereserven ohne Verrechnungssteuer. Für 2026 stellt UBS eine Erhöhung im mittleren Zehnerprozentbereich zurück."]
],
"revtitle": "Umsatz pro Quartal (Mio. $)", "revunit": "Mio. $", "epsunit": "$",
"revnote": "4 von 4 Quartalen über dem Vorjahr: +12.4 % (Dez 25), +13.8 % (Mär 26), +14.6 % (Jun 26), +11.9 % (Sep 26). Zahlen laut StockAnalysis, sie weichen von UBS ab (3. Quartal laut UBS 13'350 Mio. $).",
"margintitle": "Vorsteuermarge pro Jahr",
"marginnote": "Vorsteuermarge pro Jahr (Banken haben keine klassische operative Marge). 2023 ohne den Sondergewinn aus der CS-Übernahme (27.4 Mrd. $). 2023 und 2024 drückten die Integrationskosten die Marge, seither steigt sie wieder.",
"finnote": "<b>Hinweis für Banken:</b> Die Spalte «Op. Marge» zeigt die Vorsteuermarge, die Spalte «ROIC» die Eigenkapitalrendite (ROE laut StockAnalysis). Der Free Cashflow ist bei Banken nicht aussagekräftig, er schwankt mit Kundengeldern und Handelsbeständen. <b>2023:</b> Der Gewinn enthält einen einmaligen Buchgewinn von rund 27 Mrd. $ aus der günstigen CS-Übernahme. Darum sind EPS, ROE und KGV 2023 verzerrt, die Marge ist ohne diesen Sondergewinn gerechnet. Umsätze laut StockAnalysis in Mio. $, KGV zum Jahresende, letzte Zeile mit dem Kurs vom 2.12.2026.",
"FIN": [["2021",35502,"+9.6 %","26.7 %",2.06,-241,"12.4 %","8.3"],["2022",34177,"−3.7 %","28.1 %",2.25,21696,"13.0 %","7.8"],["2023",39614,"+15.9 %","2.0 %",8.30,31597,"(38.2 %)","(3.7)"],["2024",48029,"+21.2 %","14.2 %",1.52,16343,"6.0 %","19.2"],["2025",49596,"+3.3 %","17.9 %",2.36,32428,"8.9 %","19.0"],["Letzte 12 Mt.",54562,"+12.7 %","23.3 %",3.02,"–","10.9 %","15.3"]],
"QREV": [["Dez 24",11359],["Mär 25",12457],["Jun 25",11852],["Sep 25",12755],["Dez 25",12762],["Mär 26",14172],["Jun 26",13581],["Sep 26",14277]],
"revdec": 0,
"MARGIN": [["2021",26.7],["2022",28.1],["2023",2.0],["2024",14.2],["2025",17.9],["12 Mt.",23.3]],
"Q": [
 ["Umsatztrend","4 von 4 Quartalen über Vorjahr, Tempo aber nicht schneller (+12 % bis +15 %)",12,15],
 ["Wachstumstempo","Laut UBS +10 % bereinigt im 3. Quartal, 12 Monate +12.7 %",8,10],
 ["Operative Marge","Vorsteuermarge 23.3 % (6 Pkt.), über 5 Jahre schwankend wegen CS, zuletzt steigend (3 Pkt.)",9,15],
 ["Gewinnwachstum (EPS)","2025 +55 %, letzte 12 Monate +36 % (Erholung nach CS-Kosten)",10,10],
 ["Free Cashflow","Bei Banken nicht aussagekräftig (Daten fehlen: halbe Punkte)",5,10],
 ["ROIC","Bei Banken RoCET1: 14.8 % (6 Pkt.), steigend seit 2024 (+1)",7,15],
 ["Schulden","Nettoschulden/EBITDA bei Banken nicht anwendbar. CET1 14.7 % über Ziel, aber neue Kapitalregeln offen: halbe Punkte",5,10],
 ["Bewertung vs. eigene Historie","KGV 15.3 statt Ø 13.6, rund 12 % teurer",4,15]
],
"adwnote": ADW + "Negativ: Beim Hoch im September 2026 stand die Wochen-A/D bei 807, heute bei 745. Beim Tief vom 20.9. lag sie bei 779, beim tieferen Tief vom 23.11. bei 746. Sie fällt also mit dem Kurs. In der Erholung der letzten Woche blieb sie flach (745.8 → 745.3).",
"rsiwnote": RSIW + "Im November bis 41 gefallen, heute 47.2: neutral, kein Signal.",
"addnote": "Negativ: Die Tages-A/D fiel von 158.9 (2.11.) auf 128.8 (27.11.) und stieg seither nur leicht auf 133.4. Beim Tief vom 24.9. (38.54 CHF) lag sie bei 154.7, beim tieferen Tief vom 23.11. (36.66 CHF) bei 140.9. Käufer sind in der Erholung noch kaum zu sehen.",
"ind": [
 ["Kurs vs. EMA 50","38.63 &lt; 39.50","38.63 &gt; 37.82","Tag: knapp unter der mittelfristigen Linie. Woche: knapp darüber."],
 ["Kurs vs. EMA 200","38.63 &gt; 38.54 (knapp)","38.63 &gt; 29.82","Im Tageschart genau auf der langfristigen Linie, im Wochenchart weit darüber."],
 ["EMA 50 vs. EMA 200","50 über 200 (seit 14.4.2026)","50 über 200 (seit Juli 2021)","Langfristiger Aufwärtstrend auf beiden Zeitebenen intakt, im Tag schrumpft der Abstand."],
 ["RSI (14)","48.2","47.2","Neutral. Im Tag bullische Divergenz: tieferes Kurstief am 23.11., aber höherer RSI als am 24.9."],
 ["A/D","fällt seit Anfang November","fällt seit September","Auf beiden Zeitebenen eher Verkäufe."],
 ["Volumen","Ø 20 Tage 5.15 Mio. vs. Ø 100 Tage 5.23 Mio. Aktien","Normaler Handel."]
],
"smc": "Im Wochenchart lief UBS bis September in höheren Hochs und Tiefs (44.44 CHF am 15.7., 45.04 CHF am 8.9.). Seither tiefere Hochs und tiefere Tiefs: Tief 38.54 CHF (24.9.), Hoch 41.70 CHF (5.11.), Tief 36.66 CHF (23.11.). Das Tief vom 24.9. wurde am 20.11. nach unten gebrochen (Break of Structure nach unten). Im Tageschart entstand danach ein Doppelboden: 36.66 CHF (23.11.) und 36.69 CHF (25.11.). Seither steigt der Kurs auf 38.99 CHF (Hoch 1.12.). Der Tages-RSI lag beim Tief vom 23.11. bei 41, beim höheren Tief vom 24.9. nur bei 26: eine bullische Divergenz. Ein Tagesschluss über 39.6 CHF (über dem Hoch vom 1.12. und der Tages-EMA 50) wäre ein erster Change of Character nach oben. Bestätigt wäre die Wende erst über dem letzten tieferen Hoch von 41.26 bis 41.70 CHF (11.11. und 5.11.).",
"zones": [
 ["r","44.0–45.1 CHF","Widerstand: Hochs vom Juli bis September 2026 (43.99 bis 45.04 CHF), das Allzeithoch seit der CS-Übernahme."],
 ["r","40.7–41.7 CHF","Widerstand: tiefere Hochs vom 13.10. (40.78), 11.11. (41.26) und 5.11. (41.70 CHF)."],
 ["t","39.6 CHF","<b>Trigger:</b> Tagesschluss über 39.6 CHF (über dem Hoch vom 1.12. und der Tages-EMA 50). Bestätigung über 41.70 CHF."],
 ["s","36.6–37.8 CHF","<b>Kaufzone 1:</b> Doppelboden vom 23. und 25.11. (36.66 und 36.69 CHF) bis zur Wochen-EMA 50 (37.82 CHF)."],
 ["s","34.3–36.3 CHF","<b>Kaufzone 2:</b> Tiefs vom Mai und Juni 2026 (34.39 CHF am 12.5., 36.31 CHF am 4.6.), Ausgangspunkt des Sommeranstiegs."],
 ["r","36.4 CHF","Abbruch: Wochenschluss unter 36.4 CHF. Dann wäre der Doppelboden gebrochen und Kaufzone 2 wird wichtig."]
],
"smart": [
 "<b>UBS selbst:</b> Rückkäufe von 3 Mrd. $ für 2026, im 3. Quartal 1.8 Mrd. $. Das sind rund 2 % des Börsenwerts pro Jahr. Die Aktienzahl sank in einem Jahr um 3.2 %. Wie viel 2027 zurückgekauft wird, will UBS am 3.2.2027 sagen. Es hängt auch vom Entscheid des Parlaments ab.",
 "<b>Insider:</b> Keine Daten zu Käufen oder Verkäufen der Führung gefunden. Insider halten laut StockAnalysis 0.45 % der Aktien, Institutionen 50 %.",
 "<b>Analysten:</b> Eher positiv. StockAnalysis: 17 Analysten, Durchschnitt «Kaufen», Kursziel im Schnitt 45.43 CHF (rund 18 % über dem Kurs). Goldman Sachs senkte am 1.12.2026 das Ziel von 49 auf 47 CHF (Neutral). JP Morgan bleibt bei Overweight, RBC bei Outperform."
],
"seasnote": SEAS + "Seit 1995. Dezember im Schnitt +1.0 % (48 % positive Jahre), Januar +1.6 % (61 %), Februar −1.5 % (45 %). Stärkster Monat September (+3.5 %, 61 %).",
"T": [
 ["Trend Woche (EMA 50/200)","Kurs knapp über beiden, EMA 50 über 200",18,20],
 ["Trend Tag (EMA 50/200)","Kurs unter EMA 50, knapp über EMA 200 (Rücksetzer im Aufwärtstrend)",6,10],
 ["Struktur (SMC)","Tiefere Hochs und Tiefs seit September, Doppelboden 36.7 CHF noch ohne Bestätigung",4,20],
 ["RSI Tag/Woche","Bullische Divergenz im Tag (Tief 23.11. mit RSI 41 statt 26), Woche neutral",11,15],
 ["A/D Tag/Woche","Beide fallen mit dem Kurs",4,20],
 ["Smart Money","Start 3, Rückkäufe rund 2 % pro Jahr +3, keine Insider-Daten",6,10],
 ["Saisonalität","Dezember bis Februar gemischt (48 %, 61 %, 45 %)",3,5]
],
"pro": [
 "Weltweit grösste Vermögensverwalterin mit rund 7.3 Billionen $ Kundenvermögen und 55.1 Mrd. $ Neugeld im 3. Quartal 2026.",
 "CS-Integration fast abgeschlossen: 13.7 Mrd. $ Kosteneinsparungen erwartet, über dem Ziel von 13.5 Mrd. $.",
 "Gewinn steigt kräftig (EPS 12 Monate +36 %), Kernkapital 14.7 % über dem eigenen Ziel.",
 "Dividende 1.10 $ (+22 %), die Hälfte ohne Verrechnungssteuer, dazu Rückkäufe von 3 Mrd. $ pro Jahr.",
 "Doppelboden bei 36.7 CHF mit bullischer RSI-Divergenz, Analysten-Kursziel im Schnitt 45.43 CHF."
],
"con": [
 "Neue Kapitalregeln: 90 % Unterlegung der Auslandstöchter würde laut UBS rund 16 Mrd. $ mehr hartes Kapital binden. Das bremst Rückkäufe und die Rendite.",
 "Politisches Risiko bleibt lange: Nationalrat am 16.12.2026, mögliche Differenzen bis März 2027, ein Referendum ist möglich.",
 "Bewertung über dem eigenen Schnitt (KGV 15.3 statt 13.6, KBV 1.56 statt rund 1.1).",
 "Wachstum in den Kerngeschäften im 3. Quartal nur +3 %, das 4. Quartal wird laut UBS saisonal schwächer.",
 "Neue Altlast in den USA: Ein Senatsausschuss setzt UBS wegen alter Nazi-Konten (aus der CS) unter Druck (WSJ, 2.12.2026). Dazu fällt die A/D auf beiden Zeitebenen."
],
"todo": [
 ["t","Beobachten","Alarm bei 39.6 CHF (Trigger) und bei 37.8 CHF (oberes Ende Kaufzone 1)."],
 ["s","Timing grün","Tagesschluss über 39.6 CHF mit steigender A/D, danach über 41.70 CHF. Fundamental: Parlament mildert die 90 % ab oder erlaubt die Equity-Methode, UBS nennt am 3.2.2027 grosse Rückkäufe für 2027."],
 ["r","Abbruch","Wochenschluss unter 36.4 CHF. Dann Kaufzone 2 (34.3–36.3 CHF) beobachten."],
 ["","Nächste Termine","16.12.2026: Nationalrat zu den Kapitalregeln. 3.2.2027: Zahlen 4. Quartal 2026, vor Börsenbeginn (UBS meldet meist um 6:45 Uhr Schweizer Zeit). 8.4.2027: Generalversammlung."]
],
"bands": [{"from":44.0,"to":45.1,"type":"res"},{"from":40.7,"to":41.7,"type":"res"},{"from":36.6,"to":37.8,"type":"sup"},{"from":34.3,"to":36.3,"type":"sup"}],
"refs": [{"v":39.6,"label":"Trigger 39.6"}],
"sources": L("https://stockanalysis.com/stocks/ubs/financials/","StockAnalysis.com") + " (Stand 2.12.2026), " + L("https://stockanalysis.com/quote/swx/UBSG/statistics/","StockAnalysis UBSG Kennzahlen") + ", " + L("https://fxnewsgroup.com/forex-news/institutional/ubs-group-registers-rise-in-profit-in-q3-2026/","UBS Q3 2026 (FX News Group, 28.10.2026)") + ", " + L("https://www.finews.com/news/english-news/74187-ubs-q3-results-integration-cs-switzerland-gwm-investmentbanking-switzerland","finews: Q3 2026") + ", " + L("https://grafa.com/en/news/united-states/ubs-q3-2026-earnings-profit-revenue-buybacks","Grafa: Q3 gegen Erwartung") + ", " + L("https://www.srf.ch/news/wirtschaft/90-prozent-eigenkapital-was-der-staenderats-entscheid-fuer-die-ubs-bedeutet","SRF: Ständerat 23.9.2026") + ", " + L("https://www.watson.ch/schweiz/banken/749342716-kommission-bestaetigt-bei-lex-ubs-eigenkapital-von-90-prozent","watson/SDA: WAK-N bestätigt 90 %") + ", " + L("https://www.finews.ch/news/banken/74647-wirtschaftskommission-des-nationalrats-eigenkapitalunterlegung-ubs-beteiligungen-90-prozent-staenderat","finews: Nationalrat am 16.12.") + ", " + L("https://www.finanzen.net/nachricht/aktien/eigenkapitalvorschriften-ubs-aktie-zieht-an-neue-bewertungsmethode-soll-kapitalstreit-entschaerfen-16037052","finanzen.net: Equity-Methode") + ", " + L("https://liebefinanzen.ch/ubs-dividende/","Dividende und Termine") + ", " + L("https://stockanalysis.com/stocks/ubs/dividend/","Dividende und News") + "."
}
if __name__ == "__main__":
    json.dump(c, open(os.path.join(P, "config", "UBSG.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", sum(r[2] for r in c["Q"]), sum(r[2] for r in c["T"]))
