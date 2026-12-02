import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, P)
from helpers import L, ADW, RSIW, SEAS
c = {
"ticker": "SIE", "name": "Siemens", "datum": "02.12.2026", "waehrung": "EUR", "land": "Deutschland",
"meta": "Siemens AG · Xetra: SIE · Automatisierung und Industriesoftware, Gebäudetechnik und Stromnetze, Bahntechnik, dazu die Beteiligung an Siemens Healthineers · München, Deutschland",
"price": "260.95 €",
"pricemeta": "Schluss 02.12.2026 · 52 Wochen: 198.00 – 291.70 € · Allzeithoch 291.70 € am 28.8.2026 · Börsenwert rund 199 Mrd. €",
"verdict": "Siemens ist der grösste Industriekonzern Europas. Das Geschäftsjahr 2026 (bis September) brachte Rekorde: Aufträge 108.2 Mrd. € (+22 %), Free Cashflow 12.1 Mrd. €, im 4. Quartal Aufträge +58 %. Für 2027 plant Siemens 9 bis 11 % Umsatzwachstum. Trotzdem fiel die Aktie seit dem 12.11. von 291 € auf bis zu 245.50 €. Grund war vor allem der Ausverkauf bei KI- und Technologiewerten, dazu die Pause im Aktienrückkauf. Qualität gelb (48): Das Wachstum ist nur mittel, die Kapitalrendite tief und die Aktie teurer als im eigenen Schnitt. Timing gelb (49): Langfristiger Aufwärtstrend intakt, aber seit August eine Seitwärtsspanne zwischen rund 245 und 292 € mit fallender A/D. Wichtige Termine: Zahlen und Hauptversammlung zur Healthineers-Abspaltung am 11.2.2027.",
"about": "Siemens verdient sein Geld mit drei Industriegeschäften. Digital Industries (19.7 Mrd. € Umsatz im Geschäftsjahr 2026, Marge 19.1 %): Steuerungen und Antriebe für Fabriken sowie Industriesoftware zum Planen und Simulieren (digitaler Zwilling), ausgebaut mit den Zukäufen Altair (2025) und Dotmatics (5.1 Mrd. $). Smart Infrastructure (25.1 Mrd. €, Marge 19.5 %): Gebäudetechnik, Stromverteilung und Stromnetze, auch für Rechenzentren. Mobility (13.0 Mrd. €, Marge 8.5 %): Züge, Signaltechnik und Bahnsoftware. Dazu hält Siemens rund 67 % an Siemens Healthineers (Medizintechnik, 23.6 Mrd. € Umsatz). Diese Beteiligung soll 2027 grossteils an die Aktionäre gehen: 1 Healthineers-Aktie für 2 Siemens-Aktien. Siemens gibt das Geschäftsjahr von Oktober bis September an. Wichtig: Ab 2027 zeigt Siemens Healthineers getrennt, die Zahlen sind dann nicht mehr direkt mit früher vergleichbar.",
"why": "Im Geschäftsjahr bis September 2026 stieg die Aktie von 224.45 € auf 275.50 € (+23 %). Am 23.3.2026 lag das Jahrestief bei 198 €, am 28.8. das Allzeithoch bei 291.70 €. Seither läuft sie seitwärts. Am 12.11. meldete Siemens starke Zahlen: Rekordaufträge, Gewinn pro Aktie vor Kaufpreis-Abschreibungen 11.76 € (über der eigenen Prognose von 11.20 bis 11.50 €) und eine höhere Dividende. Im Handel sprang der Kurs bis 291.45 €, schloss aber nur bei 281.70 €. Danach fiel die Aktie im weltweiten Ausverkauf von KI- und Chipwerten: am 20.11. um rund 4 %, am 24.11. nochmals knapp 4 %, Tief am 25.11. bei 245.50 €. Je stärker Siemens sich als «Industrie-KI»-Firma zeigt, desto mehr handelt die Börse sie wie eine Technologieaktie. Am 23.11. teilte Siemens mit, den Aktienrückkauf nach dem 20.11. wegen der Healthineers-Abspaltung zu pausieren. Seit Ende November erholt sich der Kurs leicht auf 260.95 €.",
"kpis": [
 ["w","Umsatzwachstum","+5.6 %","Geschäftsjahr 2026: 83.4 Mrd. €. Ohne Währungs- und Zukaufeffekte (vergleichbar) +8 %. Im 4. Quartal +10.5 %. Ziel 2027 ohne Healthineers: vergleichbar +9 bis 11 %. Solide, aber kein Wachstumswert."],
 ["w","Operative Marge","13.5 %","Von 100 € Umsatz bleiben 13.50 € Betriebsgewinn (StockAnalysis, ganzer Konzern). Laut Siemens hat das Industriegeschäft 16.3 %, Digital Industries 19.1 %, Smart Infrastructure 19.5 %, Mobility nur 8.5 %. Seit 2022 (10.1 %) gestiegen."],
 ["w","Gewinn pro Aktie (EPS)","10.94 €","Geschäftsjahr 2026, 11 % tiefer als 2025, weil 2025 ein Verkaufsgewinn (Innomotics, 2.1 Mrd. €) dabei war. Vor Abschreibungen aus Zukäufen (EPS pre PPA): 11.76 €. Ziel 2027 ohne Healthineers: 10.20 bis 10.80 € nach 9.27 € (+10 bis +17 %)."],
 ["r","ROIC","7.7 %","Auf 100 € investiertes Kapital verdient Siemens knapp 8 € (StockAnalysis). Tief, auch weil grosse Zukäufe viel Kapital binden. Leicht steigend (2022: 5.0 %). Eigenkapitalrendite 13 %."],
 ["g","Free Cashflow","12.1 Mrd. €","Rekord, +12 % zum Vorjahr, 14.5 % vom Umsatz. Free Cashflow ist das Geld, das nach Investitionen übrig bleibt. Auf den Börsenwert gerechnet 6.1 % pro Jahr."],
 ["w","Nettoschulden","34.3 Mrd. €","Ganzer Konzern inklusive der Finanzierungs-Sparte (sie leiht Kunden Geld wie eine Bank): 2.3 Jahresgewinne vor Abschreibungen (EBITDA). Nur das Industriegeschäft laut Siemens: 4.8 Mrd. €, das 0.3-Fache des EBITDA. Gut tragbar."],
 ["w","KGV","24.1","Du zahlst gut 24 Jahresgewinne. Eigener Schnitt der Geschäftsjahre 2022 bis 2026: 19.1. Also rund 26 % teurer als üblich. Auf die erwarteten Gewinne gerechnet rund 21 bis 23."],
 ["w","Dividende","2.1 %","Vorschlag 5.50 € pro Aktie (Vorjahr 5.35 €), einmal im Jahr, Zahlung kurz nach der Hauptversammlung im Februar 2027 (geplant 11.2.2027, noch nicht bestätigt). In Euro, deutsche Quellensteuer 26.375 %, davon 15 % in der Schweiz anrechenbar."]
],
"revtitle": "Umsatz pro Quartal (Mio. €)", "revunit": "Mio. €", "epsunit": "€",
"revnote": "Geschäftsjahr von Oktober bis September. 3 der letzten 4 Quartale über dem Vorjahr: +4.3 % (Dez 25), ±0 % (Mär 26, 1 Mio. € weniger), +7.3 % (Jun 26), +10.5 % (Sep 26). Das Wachstum beschleunigt sich. Inklusive Healthineers.",
"marginnote": "Operative Marge des ganzen Konzerns nach StockAnalysis. 2025 drückten Sonderkosten im 4. Quartal (Marge 8.1 %). Siemens selbst nennt für das Industriegeschäft 16.3 % (2026).",
"finnote": "<b>Hinweis:</b> Geschäftsjahre bis 30. September. Zahlen nach StockAnalysis (inklusive Healthineers). EPS = Gewinn pro Aktie, 2025 mit Verkaufsgewinn Innomotics. KGV zum Geschäftsjahresende, Schnitt 2022 bis 2026: 19.1. Die letzte Zeile zeigt das Geschäftsjahr 2026 mit dem KGV zum Kurs vom 2.12.2026.",
"FIN": [["GJ 2022",71977,"+15.6 %","10.1 %",4.59,8157,"5.0 %","21.5"],["GJ 2023",74882,"+4.0 %","12.6 %",9.91,10093,"7.9 %","13.5"],["GJ 2024",75930,"+1.4 %","12.5 %",10.38,9577,"8.3 %","17.0"],["GJ 2025",78914,"+3.9 %","11.5 %",12.11,10812,"6.9 %","18.5"],["GJ 2026",83372,"+5.6 %","13.5 %",10.82,12096,"7.7 %","24.9"],["Letzte 12 Mt.",83372,"+5.6 %","13.5 %",10.82,12096,"7.7 %","24.1"]],
"QREV": [["Dez 24",18353],["Mär 25",19757],["Jun 25",19377],["Sep 25",21426],["Dez 25",19139],["Mär 26",19756],["Jun 26",20794],["Sep 26",23683]],
"revdec": 0,
"MARGIN": [["2022",10.1],["2023",12.6],["2024",12.5],["2025",11.5],["2026",13.5],["12 Mt.",13.5]],
"Q": [
 ["Umsatztrend","3 von 4 Quartalen über Vorjahr (März 2026 gleich hoch), zuletzt beschleunigt",8,15],
 ["Wachstumstempo","Vergleichbar +8 % im Geschäftsjahr 2026",6,10],
 ["Operative Marge","13.5 % (3 Pkt.), seit 2022 von 10.1 % gestiegen (6 Pkt.)",9,15],
 ["Gewinnwachstum (EPS)","Ausgewiesen 3 Jahre rund +3 % pro Jahr (2 Pkt.), verzerrt durch Verkaufsgewinn 2025. Bereinigt: Gewinn im 4. Quartal +32 %, Ziel 2027 +10 bis 17 %. Mittelwert",5,10],
 ["Free Cashflow","Positiv, in 3 der letzten 4 Jahre gestiegen (2024 leicht tiefer), jetzt Rekord",6,10],
 ["ROIC","7.7 % (2 Pkt.), leicht steigend (+1)",3,15],
 ["Schulden","Konzern 2.3 (5 Pkt.), Industriegeschäft 0.3 (9 Pkt.). Mittelwert, weil die Finanzierungs-Sparte die Konzernzahl aufbläht",7,10],
 ["Bewertung vs. eigene Historie","KGV 24.1 statt Ø 19.1, rund 26 % teurer",4,15]
],
"adwnote": ADW + "Negativ: Im August stand die Wochen-A/D bei 169.8 (Kurs 289.85 €). Mitte September lag der Kurs mit 264 € fast gleich hoch wie heute, die A/D bei 167.5. Heute steht sie bei 153.3. Bei ähnlichem Kurs also deutlich tiefer: Grosse Anleger haben eher verkauft.",
"rsiwnote": RSIW + "Seit Mai zwischen 44 und 65. Heute 48: neutral, kein Signal.",
"addnote": "Negativ: Am Tief vom 15.9. (257.65 €) lag die Tages-A/D bei 10.1, am Tief vom 23.10. (254.50 €) bei 7.7, am Tief vom 25.11. (245.50 €) nur noch bei 3.3. Kurs und A/D machen tiefere Tiefs. Seit dem 30.11. dreht die A/D leicht nach oben (0.6 → 2.1).",
"ind": [
 ["Kurs vs. EMA 50","261.0 &lt; 266.2","261.0 &gt; 258.0","Tag: unter der mittelfristigen Linie. Woche: knapp darüber."],
 ["Kurs vs. EMA 200","261.0 &lt; 261.9 (knapp)","261.0 &gt; 209.3","Tag: seit dem 24.11. knapp unter der langfristigen Linie. Woche: weit darüber."],
 ["EMA 50 vs. EMA 200","50 über 200 (seit 23.4.2026)","50 über 200 (seit Oktober 2020)","Beide Zeitebenen im Aufwärtstrend, der Abstand im Tag schrumpft."],
 ["RSI (14)","48.3","48.1","Tag: am 25.11. bei 36, jetzt steigend. Keine bullische Divergenz, das Tief vom 25.11. hatte den tiefsten RSI."],
 ["A/D","tiefere Tiefs mit dem Kurs","fällt seit August","Auf beiden Zeitebenen eher Verkäufe."],
 ["Volumen","Ø 20 Tage 1.17 Mio. vs. Ø 100 Tage 1.01 Mio. Aktien","Mehr Handel im Abverkauf."]
],
"smc": "Im Wochenchart ist der grosse Trend aufwärts: Tief 162.38 € (April 2025), 202.40 € (März 2026), danach Allzeithoch 291.70 € (28.8.2026). Seit August läuft Siemens seitwärts. Oben: Hochs 291.70 € (28.8.), 286.30 € (29.9.) und 291.45 € (12.11.). Unten: Tiefs 257.65 € (15.9.), 254.50 € (23.10.) und 245.50 € (25.11.). Die Tiefs werden tiefer, die Hochs halten sich: eher Verteilung (Verkäufer geben ab) als Sammeln, dazu passt die fallende A/D. Nach dem Hoch vom 12.11. folgten im Tageschart tiefere Hochs: 280.30 € (13.11.), 274.55 € (17.11.), 272.35 € (19.11.), 266.55 € (23.11.). Ein Tagesschluss über 266.55 € wäre ein erster Change of Character nach oben (Wechsel der Richtung). Haltestellen darunter: 245 bis 255 € (Tiefs Oktober und November), dann 236 bis 240 € (Tiefs vom 24.2. und 24.4.2026), dann 198 bis 216 € (Tiefs März 2026 und November 2025).",
"zones": [
 ["r","280–292 €","Widerstand: Hoch vom 5.11. (280.40 €), Hoch vom 12.11. (291.45 €) und Allzeithoch 291.70 €. Obergrenze der Seitwärtsspanne."],
 ["r","270–275 €","Widerstand: Hochs vom 17. und 19.11. (272.35 bis 274.55 €)."],
 ["t","267 €","<b>Trigger:</b> Tagesschluss über 266.55 € (letztes tieferes Hoch vom 23.11.), damit auch über der Tages-EMA 50 (266.2 €)."],
 ["s","245–255 €","<b>Kaufzone 1:</b> Untergrenze der Spanne, Tiefs vom 23.10. (254.50 €) und 25.11. (245.50 €), Wochen-EMA 50 (258 €) knapp darüber."],
 ["s","236–240 €","<b>Kaufzone 2:</b> Tiefs vom 24.2. (236.05 €) und 24.4.2026 (239.35 €), Ausbruchsbereich vom Frühling."],
 ["r","244 €","Abbruch: Wochenschluss unter 244 €. Dann wäre die Spanne seit August nach unten gebrochen, nächste grosse Haltestelle 198 bis 216 €."]
],
"smart": [
 "<b>Siemens selbst:</b> Rückkauf seit 1.7.2026 rund 6.66 Mio. Aktien, das sind knapp 1 % aller Aktien. In 12 Monaten sank die Aktienzahl um 1.2 % (StockAnalysis). Seit dem 20.11. pausiert der Rückkauf wegen der Healthineers-Abspaltung, ein neuer Start ist nicht bekannt. Laut Berichten sind Zukäufe bis 10 Mrd. € denkbar.",
 "<b>Insider:</b> Am 26.3.2026 kauften zwei Personen aus dem Umfeld von Aufsichtsrätin Nathalie von Siemens je rund 500 Aktien zu 209.77 € (je rund 105'000 €). Das ist über 6 Monate her und klein. Neuere Insider-Geschäfte nicht gefunden.",
 "<b>Analysten:</b> Eher positiv. FactSet (17./18.11.2026): 27 Analysten, Kursziel im Schnitt rund 309 € (232 bis 345 €), von den letzten 10 Studien 6× Kaufen, 3× Halten, 1× Verkaufen. Deutsche Bank am 20.11.: Halten, Ziel 275 €."
],
"seasnote": SEAS + "Seit 1996. Dezember im Schnitt +3.0 % (69 % positive Jahre), Januar +1.1 % (50 %), Februar −0.6 % (47 %). Stärkster Monat November (+5.2 %, 80 %).",
"T": [
 ["Trend Woche (EMA 50/200)","Kurs knapp über beiden, EMA 50 über 200",18,20],
 ["Trend Tag (EMA 50/200)","Kurs knapp unter beiden, EMA 50 aber noch über 200 (Rücksetzer)",5,10],
 ["Struktur (SMC)","Seitwärts 245–292 € seit August, Tiefs zuletzt tiefer, im Tag tiefere Hochs seit 12.11.",7,20],
 ["RSI Tag/Woche","Tages-RSI dreht aus 36 nach oben, Wochentrend intakt, aber keine Divergenz",10,15],
 ["A/D Tag/Woche","Beide fallen mit dem Kurs, Woche deutlich tiefer bei gleichem Kurs",3,20],
 ["Smart Money","Start 3, Insider-Käufe älter als 6 Monate, Rückkauf rund 1 % pro Jahr und pausiert",3,10],
 ["Saisonalität","Dezember stark (69 %), Januar und Februar gemischt (50 % und 47 %)",3,5]
],
"pro": [
 "Rekordaufträge: 108.2 Mrd. € im Geschäftsjahr 2026, im 4. Quartal +58 %, Auftragsbestand 143 Mrd. €.",
 "Rekord-Free-Cashflow von 12.1 Mrd. €, das Industriegeschäft hat kaum Nettoschulden (0.3× EBITDA).",
 "Ziel 2027: Umsatz vergleichbar +9 bis 11 %, Gewinn pro Aktie ohne Healthineers +10 bis 17 %.",
 "Stark bei Automatisierung, Industriesoftware und Stromtechnik für Rechenzentren. Margen in diesen Sparten über 19 %.",
 "Dividende seit Jahren steigend (4.25 € für 2022, 5.50 € vorgeschlagen für 2026)."
],
"con": [
 "Rund 26 % teurer als der eigene KGV-Schnitt, das Wachstum ist nur mittel.",
 "Tiefe Kapitalrendite (ROIC 7.7 %) wegen grosser Zukäufe. Weitere Zukäufe bis 10 Mrd. € sind denkbar.",
 "Die Aktie hängt zunehmend an der KI-Stimmung und fällt mit Chipwerten.",
 "Mobility hat nur 8.5 % Marge, die Aufträge dort sind von Grossprojekten geprägt.",
 "Rückkauf pausiert, offene Steuerfrage bei der Healthineers-Abspaltung, A/D fällt auf beiden Zeitebenen."
],
"todo": [
 ["t","Beobachten","Alarm bei 267 € (Trigger) und bei 255 € (oberes Ende Kaufzone 1)."],
 ["s","Timing grün","Tagesschluss über 267 € mit steigender A/D, danach über 275 €. Fundamental: Aufträge im 1. Quartal 2027 bleiben hoch, Prognose 2027 bestätigt."],
 ["r","Abbruch","Wochenschluss unter 244 €. Dann Kaufzone 2 (236–240 €) und darunter 198–216 € beobachten."],
 ["","Nächste Zahlen","11. Februar 2027 (1. Quartal Geschäftsjahr 2027), gleicher Tag wie die geplante Hauptversammlung mit Abstimmung über die Healthineers-Abspaltung (noch nicht bestätigt)."]
],
"bands": [{"from":280,"to":292,"type":"res"},{"from":270,"to":275,"type":"res"},{"from":245,"to":255,"type":"sup"},{"from":236,"to":240,"type":"sup"}],
"refs": [{"v":267,"label":"Trigger 267"}],
"sources": L("https://stockanalysis.com/quote/etr/SIE/financials/","StockAnalysis.com") + " (Stand 2.12.2026), " + L("https://stockanalysis.com/quote/etr/SIE/financials/ratios/","StockAnalysis: Kennzahlen") + ", " + L("https://press.siemens.com/global/en/pressrelease/earnings-release-and-financial-results-q4-fy-2026","Siemens Q4 GJ 2026 (12.11.2026)") + ", " + L("https://www.siemens.com/de-de/company/investor-relations/financial-calendar/","Siemens Finanzkalender") + ", " + L("https://aktiencheck.de/artikel/siemens-aktienanalyse-auftragseingang-im-schlussquartal-58-prozent-aber-die","aktiencheck: Analyse 25.11.2026") + ", " + L("https://aktiencheck.de/artikel/siemens-aktie-sechs-monats-tief-healthineers-woche-kw47-2026","aktiencheck: Sechs-Monats-Tief 20.11.2026") + ", " + L("https://www.kapitalmarktexperten.de/siemens-healthineers-abstimmung-im-februar-2027/","Kapitalmarktexperten: Abspaltung") + ", " + L("https://goldesel.de/aktien/news/siemens-aktie-im-fokus-insiderkaufe-von-von-siemens-familie-am-xetra-tag-analysten-bleiben-vorsichtig","Goldesel: Insiderkäufe") + "."
}
if __name__ == "__main__":
    json.dump(c, open(os.path.join(P, "config", "SIE.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", sum(r[2] for r in c["Q"]), sum(r[2] for r in c["T"]))
