import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, P)
from helpers import L, ADW, RSIW, SEAS
c = {
"ticker": "HOOD", "name": "Robinhood Markets", "datum": "22.12.2026", "waehrung": "USD", "land": "USA",
"meta": "Robinhood Markets, Inc. · NASDAQ: HOOD · Online-Broker (Aktien, Optionen, Krypto, Prognosemärkte, Sparkonten, Kreditkarte) · Menlo Park, USA",
"price": "75.31 $",
"pricemeta": "Schluss 22.12.2026 · 52 Wochen: 61.26 bis 126.74 $ · Allzeithoch 153.86 $ (Woche vom 6.10.2025)",
"verdict": "Robinhood wächst weiter: Im Quartal bis September 2026 gab es einen Rekordumsatz von 1.42 Mrd. $ (+12 %), 15.7 Mrd. $ neue Kundengelder und 5.2 Mio. zahlende Gold-Kunden (+34 %). Die Marge ist mit 45.7 % sehr hoch, und die Firma hat mehr Bargeld als Schulden. Darum Qualität hellgrün (64). Aber der Gewinn pro Aktie sinkt (Q3: 0.51 $, −16 %), der Kryptohandel hat sich halbiert, und der Kapitalertrag (ROIC) ist mit 6.7 % schwach. Die Aktie fiel vom Hoch 153.86 $ (Oktober 2025) um rund 60 % auf 61.26 $ (25.11.2026) und steht heute bei 75.31 $. Timing orange (44): Seit Mitte November eine Range zwischen 61 und 76 $ mit einem höheren Tief am 16.12. Heute schliesst der Kurs genau an der Oberkante. Der Trigger bei 76 $ ist noch nicht ausgelöst. Insider verkaufen seit Februar laufend, gekauft hat keiner. Keine Anlageberatung.",
"about": "Robinhood ist ein Online-Broker aus den USA. Kunden handeln Aktien, Optionen (Wetten auf steigende oder fallende Kurse mit Hebel), Kryptowährungen und seit 2025 auch Ereignis-Verträge (Prognosemärkte: Wetten auf Sportresultate, Wahlen oder Zinsentscheide). Dazu kommen Sparkonten, Altersvorsorge-Konten, eine Kreditkarte und das Abo Robinhood Gold (höhere Zinsen auf Bargeld, günstigere Kredite). Über die Krypto-Börse Bitstamp ist Robinhood auch in Europa aktiv. Im Quartal bis September 2026 kamen 61 % des Umsatzes aus dem Handel (Transaktionen: Optionen 399 Mio. $, Prognosemärkte 173 Mio. $, Aktien 121 Mio. $, Krypto 120 Mio. $), 29 % aus Zinsen auf Kundengeld und Krediten (415 Mio. $) und 10 % aus Sonstigem (142 Mio. $, u. a. Gold-Abos). Ende November 2026 hatte Robinhood 28.8 Mio. Kunden mit Geld auf dem Konto und verwaltete 362.9 Mrd. $ Kundenvermögen.",
"why": "2025 war ein Rekordjahr: Der Kurs verdreifachte sich, im Oktober 2025 erreichte die Aktie 153.86 $. Seit Anfang Dezember 2025 fiel sie bis zum Tief vom 25.11.2026 (61.26 $) um rund 60 %. Hauptgrund ist Krypto: Im Quartal bis September 2026 sank der Krypto-Umsatz um 55 % auf 120 Mio. $, im November 2026 lag das Krypto-Handelsvolumen 48 % unter dem Vorjahr. Dazu kommen tiefere Zinseinnahmen (Q3: −9 %). Laut Firma verschiebt jede Zinsänderung um 0.25 Prozentpunkte den Umsatz um rund 1.5 %. Nach jeder der letzten vier Quartalszahlen fiel die Aktie. Am 27.10.2026 lag der Umsatz mit 1.42 Mrd. $ knapp unter der Erwartung von 1.43 Mrd. $, der Gewinn pro Aktie sank um 16 %. Die Aktie fiel am nächsten Tag vorbörslich um 8.7 %. Im November sanken die Kundenvermögen gegenüber Oktober um 5 % auf 362.9 Mrd. $ und das Kreditvolumen für Wertpapierkäufe (Margin) um 15 %. Fazit: Das Geschäft wächst, aber der Gewinn hängt stark an Krypto-Stimmung und Handelslaune der Kunden. Die Börse zahlt dafür nicht mehr das hohe KGV von 2025.",
"kpis": [
 ["g","Umsatzwachstum","+20.9 %","Letzte 12 Monate bis September 2026: 5.08 Mrd. $. Das Tempo sinkt aber: 2025 waren es +51.6 %, im Quartal bis September 2026 nur noch +12 %."],
 ["g","Operative Marge","45.7 %","Letzte 12 Monate. Von 100 $ Umsatz bleiben rund 46 $ Betriebsgewinn. Sehr hoch. 2023 war die Marge noch tief negativ (−28.7 %)."],
 ["w","Gewinn pro Aktie (EPS)","2.17 $","Letzte 12 Monate nach den offiziellen Regeln (GAAP). 2025: 2.05 $ (+31 %). Im Quartal bis September 2026 aber nur 0.51 $, 16 % weniger als vor einem Jahr. Ohne Sondereffekte 0.60 $ (−2 %)."],
 ["r","ROIC","6.7 %","Kapitalrendite: Auf 100 $ eingesetztes Kapital verdient Robinhood rund 7 $. Schwach und tiefer als 2025 (10.0 %). Bei einem Broker ist die Zahl verzerrt, weil viel Kundengeld in der Bilanz steht."],
 ["w","Free Cashflow","3.01 Mrd. $","Letzte 12 Monate. Bei einem Broker schwankt diese Zahl stark, weil Kundengeld und Kredite an Kunden mitzählen. In 3 der letzten 5 Jahre negativ (2021, 2022, 2024)."],
 ["g","Nettocash","2.28 Mrd. $","Robinhood hat 24.83 Mrd. $ Bargeld und 22.55 Mrd. $ Schulden. Die Schulden finanzieren vor allem die Kredite an Kunden. Netto bleibt ein Plus."],
 ["w","KGV","34.7","Kurs-Gewinn-Verhältnis: Du zahlst das 34.7-Fache des Jahresgewinns. Eigener Schnitt nur über 2 Jahre mit Gewinn: 38.7 (2024: 23.3, 2025: 54.0). Rund 10 % günstiger als üblich. Auf den erwarteten Gewinn: 27.4."],
 ["r","Dividende","keine","Robinhood zahlt keine Dividende. Die Firma kauft eigene Aktien zurück: Programm über 1.5 Mrd. $, erneuert im März 2026, für rund drei Jahre. Das sind etwa 0.7 % des Börsenwerts pro Jahr."]
],
"revtitle": "Umsatz pro Quartal (Mio. $)", "revunit": "Mio. $", "epsunit": "$",
"revnote": "Alle 4 letzten Quartale über dem Vorjahr (+27, +15, +32 und +12 %). Das Wachstum schwankt stark mit dem Handel der Kunden, vor allem mit Krypto. Rekordumsatz im Quartal bis September 2026: 1'424 Mio. $.",
"marginnote": "Operative Marge. 2021 bis 2023 Verlust (viel Lohn in Aktien nach dem Börsengang 2021). Seit 2024 hohe Gewinne.",
"finnote": "<b>Hinweis:</b> Geschäftsjahr = Kalenderjahr. «Letzte 12 Mt.» = Oktober 2025 bis September 2026. KGV jeweils Ende Jahr, 2021 bis 2023 Verlust. Free Cashflow = operativer Cashflow minus Investitionen. Bei einem Broker stark verzerrt durch Kundengeld und Kundenkredite. Quelle: StockAnalysis.com.",
"FIN": [["2021",1815,"+89.5 %","−90.4 %",-7.49,-948,"−21.6 %","neg."],["2022",1358,"−25.2 %","−72.2 %",-1.17,-880,"−9.8 %","neg."],["2023",1865,"+37.3 %","−28.7 %",-0.61,1179,"−5.6 %","neg."],["2024",2951,"+58.2 %","35.7 %",1.56,-170,"8.1 %","23.3"],["2025",4473,"+51.6 %","46.8 %",2.05,1623,"10.0 %","54.0"],["Letzte 12 Mt.",5082,"+20.9 %","45.7 %",2.17,3010,"6.7 %","34.7"]],
"QREV": [["Dez 24",1014],["Mär 25",927],["Jun 25",989],["Sep 25",1274],["Dez 25",1283],["Mär 26",1067],["Jun 26",1308],["Sep 26",1424]],
"revdec": 0,
"MARGIN": [["2021",-90.4],["2022",-72.2],["2023",-28.7],["2024",35.7],["2025",46.8],["12 Mt.",45.7]],
"Q": [
 ["Umsatztrend","4 von 4 Quartalen über Vorjahr (+27, +15, +32, +12 %), aber ohne klare Beschleunigung",12,15],
 ["Wachstumstempo","+20.9 % in 12 Monaten (5.08 Mrd. $), 2025 sogar +51.6 %",10,10],
 ["Operative Marge","45.7 % (9 Pkt.). Trend 5 Jahre klar steigend, von −90 % auf +46 % (6 Pkt.)",15,15],
 ["Gewinnwachstum (EPS)","2025 +31 %, aber aktuell schwach: Q3 GAAP −16 %, bereinigt −2 %. Stufe 0 bis 5 %",2,10],
 ["Free Cashflow","Heute positiv (3.01 Mrd. $), aber stark schwankend: 2021, 2022 und 2024 negativ",6,10],
 ["ROIC","6.7 %: unter 10 % (2 Pkt.), fallend von 10.0 % im Jahr 2025 (−1)",1,15],
 ["Schulden","Netto-Cash 2.28 Mrd. $",10,10],
 ["Bewertung vs. eigene Historie","KGV 34.7 gegen eigenen Schnitt 38.7, rund 10 % günstiger. Nur 2 Jahre Gewinn-Historie und knapp an der Grenze, darum etwas unter 10",8,15]
],
"adwnote": ADW + "Klar negativ: Die Wochen-A/D stand im September 2025 bei 2'531 und im Juni 2026 bei 1'818. Am 7.12.2026 lag sie bei 1'145, heute bei 1'245. Beim Tief im März 2026 (63.51 $) lag sie bei 1'715, beim Tief im November (61.26 $) bei 1'291. Sie fiel also mit dem Kurs, über Monate wurde mehr verkauft als gekauft. Seit Anfang Dezember dreht sie leicht nach oben.",
"rsiwnote": RSIW + "Bullische Divergenz: Beim Tief Ende März 2026 (63.51 $) lag der Wochen-RSI bei 33, beim tieferen Tief im November (61.26 $) bei 37. Der Kurs fiel tiefer, der Verkaufsdruck war aber kleiner. Heute 42.5, neutral.",
"addnote": "Positiv: Am 1.12. schloss der Kurs bei 73.83 $ mit einer Tages-A/D von 732.7. Heute schliesst er bei 75.31 $ mit einer A/D von 802.8, dem höchsten Wert seit Ende Oktober. Beim Tief vom 25.11. lag die A/D bei 715.4, beim höheren Tief am 16.12. bei 746.6. In der Range wird also eingesammelt.",
"ind": [
 ["Kurs vs. EMA 50","75.3 &lt; 79.3","75.3 &lt; 90.0","Unter der mittleren Linie auf beiden Zeitebenen. Tag nur 5 % darunter."],
 ["Kurs vs. EMA 200","75.3 &lt; 90.9","75.3 &gt; 65.6","Woche über der langfristigen Linie, Tag klar darunter."],
 ["EMA 50 vs. EMA 200","50 unter 200 (seit 12.11.2026)","50 über 200 (seit November 2024)","Grosser Trend noch aufwärts, kurzer Trend abwärts."],
 ["RSI (14)","53.2","42.5","Tag aus 22.8 (20.11.) nach oben gedreht, Woche mit bullischer Divergenz."],
 ["A/D","höher bei gleichem Kurs","fällt seit Juni, dreht leicht","Tag positiv, Woche negativ."],
 ["Volumen","Ø 20 Tage 18.9 Mio. vs. Ø 100 Tage 20.1 Mio. Aktien","Etwas ruhiger als üblich. Der Ausverkauf im November kam mit viel Volumen."]
],
"smc": "Im Wochenchart: Allzeithoch 153.86 $ (Oktober 2025), dann ein tieferes Hoch bei 139.75 $ (Dezember 2025) und der Absturz bis 63.51 $ (Ende März 2026). Danach höhere Hochs (93.32 $ im April, 120.05 $ im Juli, 126.74 $ am 23.9.) und ein höheres Tief (83.68 $ im Juli). Diese Aufwärtsstruktur brach im Oktober: Am 5.11. fiel der Kurs unter das Tief vom Juli (83.68 $), am 20.11. unter das Tief vom März (63.51 $). Tiefpunkt 61.26 $ am 25.11. Seither läuft eine kleine Range zwischen rund 61 und 76 $. Die Oberkante wurde dreimal getestet (75.87 $ am 1.12., 75.30 $ am 10.12., 75.83 $ am 21.12.). Unten kam am 16.12. ein höheres Tief bei 62.90 $. Die Tages-A/D steigt in der Range: Das spricht für Akkumulation, also Käufer, die einsammeln. Der Fall unter das März-Tief und die schnelle Rückkehr sehen nach einem Fehlausbruch (Spring) aus. Bestätigt ist das erst mit einem Tagesschluss über 76 $. Darüber liegen 79 $ (Tages-EMA 50) und 90 bis 94 $ (Tages-EMA 200, Wochen-EMA 50, Hochs vom April und Mai).",
"zones": [
 ["r","111 bis 120 $","Widerstand: Hochs vom Juni, Juli und Oktober 2026 (112.50, 120.05 und 111.99 $)."],
 ["r","90 bis 94 $","Widerstand: Tages-EMA 200 (90.93 $), Wochen-EMA 50 (89.95 $) und Hochs vom April und Mai 2026 (93.32 und 94.40 $)."],
 ["t","76 $","<b>Trigger:</b> Tagesschluss über der Range-Oberkante (75.87 $ am 1.12.). Ein Wochenschluss darüber bestätigt den Ausbruch."],
 ["s","61 bis 66 $","<b>Kaufzone 1:</b> Unterkante der Range: Tiefs vom 25.11. (61.26 $), 16.12. (62.90 $) und März 2026 (63.51 $), dazu die Wochen-EMA 200 (65.63 $)."],
 ["s","48 bis 55 $","<b>Kaufzone 2:</b> Wochenschlüsse Ende April bis Anfang Mai 2025 (48.59 bis 54.65 $), von dort startete die grosse Rally 2025."],
 ["r","61 $","Abbruch: Wochenschluss unter dem Tief vom 25.11. (61.26 $). Dann wäre die Range gescheitert, nächste Haltestelle 48 bis 55 $."]
],
"smart": [
 "<b>Robinhood selbst:</b> Aktienrückkauf mit 1.5 Mrd. $ für rund drei Jahre (erneuert im März 2026). Im Quartal bis März 2026 kaufte Robinhood für 250 Mio. $ zurück (im Schnitt rund 81 $), im Quartal bis September nur noch für 25 Mio. $ (rund 105 $). Seit 2024 insgesamt 1.3 Mrd. $. Die Aktienzahl sank in 12 Monaten leicht um 0.4 % auf 900.5 Mio. Löhne in Aktien: 80 Mio. $ im Quartal bis September.",
 "<b>Insider-Verkäufe:</b> Chef Vlad Tenev verkaufte 2026 dreimal nach einem festen Plan (10b5-1, beschlossen im September 2025): 375'000 Aktien im April (rund 70 $), 375'000 im Juli (rund 116 $) und 259'166 am 21.9. (32.5 Mio. $, rund 125.58 $). Mitgründer Baiju Bhatt verkaufte am 23.2. 65'694 Aktien zu 72.30 $ (4.7 Mio. $). Käufe von Insidern am Markt: keine gefunden. Tenev hält weiter rund 48 Mio. Aktien mit Stimmrecht-Vorteil (Klasse B).",
 "<b>Analysten:</b> 34 Analysten, Kursziel im Schnitt 116.53 $ (StockAnalysis, 20.12.). Im Oktober lag es noch bei 134.90 $. Die Ziele werden also gesenkt.",
 "<b>Leerverkäufer:</b> 40.8 Mio. Aktien leerverkauft, 5.2 % der handelbaren Aktien. Leerverkäufer wetten auf fallende Kurse.",
 "<b>Schwankung:</b> Beta 2.57. Die Aktie bewegt sich im Schnitt rund 2.5-mal so stark wie der Gesamtmarkt."
],
"seasnote": SEAS + "Daten erst seit dem Börsengang 2021, nur 4 bis 5 Jahre. Januar +3.8 % (40 % positive Jahre), Februar −11.4 % (0 %), März −2.4 % (40 %). Schwach und wenig aussagekräftig.",
"T": [
 ["Trend Woche (EMA 50/200)","Kurs über EMA 200 (65.6), unter EMA 50 (90.0), EMA 50 über 200 aber fallend: tiefer Rücksetzer im Aufwärtstrend",12,20],
 ["Trend Tag (EMA 50/200)","Kurs unter beiden, EMA 50 unter 200 seit 12.11. Abstand zur EMA 50 klein, zur EMA 200 gross",1,10],
 ["Struktur (SMC)","Bruch nach unten im November. Seither Range 61 bis 76 $ mit höherem Tief (62.90 $ am 16.12.), Ausbruch noch offen",8,20],
 ["RSI Tag/Woche","Bullische Divergenz auf beiden Zeitebenen (Woche 33 zu 37, Tag 22.8 zu 30.6), Tag heute 53",12,15],
 ["A/D Tag/Woche","Tag positiv (höher bei gleichem Kurs), Woche fällt seit Monaten mit dem Kurs",10,20],
 ["Smart Money","Start 3, gehäufte Insider-Verkäufe −3. Rückkauf unter 2 % des Börsenwerts pro Jahr",0,10],
 ["Saisonalität","Januar bis März überwiegend negativ, Trefferquote unter 50 %, wenig Daten",1,5]
],
"pro": [
 "Rekordumsatz im Quartal bis September 2026: 1.42 Mrd. $ (+12 %). Das bereinigte Betriebsergebnis vor Abschreibungen (EBITDA) erreichte mit 808 Mio. $ ebenfalls einen Rekord, Marge 57 %.",
 "Starke Nettoeinzahlungen: 15.7 Mrd. $ im Quartal bis September, 82.4 Mrd. $ in 12 Monaten bis November. Kunden bringen also laufend neues Geld.",
 "Robinhood Gold wächst: 5.2 Mio. zahlende Kunden (+34 %). Bei neuen Kunden schliessen rund 40 % das Abo ab. Das sind wiederkehrende Einnahmen.",
 "Prognosemärkte als neuer Motor: 173 Mio. $ Umsatz im Quartal bis September (mehr als 6-mal so viel wie vor einem Jahr), im November 6.5 Mrd. gehandelte Verträge (+117 %).",
 "Netto mehr Bargeld als Schulden (2.28 Mrd. $), Kosten im Griff: Kostenrahmen 2026 am oberen Ende um 25 Mio. $ gesenkt.",
 "Charttechnisch: Fehlausbruch unter das März-Tief, höheres Tief am 16.12., steigende Tages-A/D und bullische RSI-Divergenz."
],
"con": [
 "Krypto bricht ein: Umsatz −55 % im Quartal bis September, Handelsvolumen im November −48 % gegenüber Vorjahr.",
 "Der Gewinn pro Aktie sinkt (Q3: −16 %). Die Kosten stiegen um 16 %, die Vorsorge für Kreditausfälle von 26 auf 71 Mio. $.",
 "Zinseinnahmen fallen (Q3: −9 %). Tiefere US-Zinsen drücken den Umsatz weiter.",
 "Das Geschäft hängt an der Handelslaune der Kunden. In schwachen Börsenphasen sinken Umsatz und Gewinn schnell (2022: Umsatz −25 %).",
 "Insider verkaufen laufend, keiner kauft. Der Chef hält dank Klasse-B-Aktien viel Stimmrecht.",
 "Sehr schwankungsreich (Beta 2.57). Nach den letzten vier Quartalszahlen fiel die Aktie jedes Mal."
],
"todo": [
 ["t","Beobachten","Alarm bei 76 $ (Trigger) und 66 $ (oberes Ende Kaufzone 1)."],
 ["s","Timing grün","Tagesschluss über 76 $ und danach ein Wochenschluss über der Range, am besten mit weiter steigender A/D. Oder ein Rücksetzer in 61 bis 66 $, der per Wochenschluss über 61 $ hält. Fundamental: Nettoeinzahlungen und Gold-Kunden müssen weiter wachsen, und der Gewinn pro Aktie muss wieder über dem Vorjahr liegen."],
 ["r","Abbruch","Wochenschluss unter 61 $. Dann ist die nächste Haltestelle 48 bis 55 $ (Bereich April und Mai 2025)."],
 ["","Nächste Zahlen","Quartal bis Dezember 2026: voraussichtlich Februar 2027 (Termin noch nicht bestätigt, im Vorjahr am 10.2.). Monatliche Kundendaten für Dezember kommen Mitte Januar. Handel am Wochenende soll laut Berichten im Januar 2027 starten."]
],
"bands": [{"from":111,"to":120,"type":"res"},{"from":90,"to":94,"type":"res"},{"from":61,"to":66,"type":"sup"},{"from":48,"to":55,"type":"sup"}],
"refs": [{"v":76,"label":"Trigger 76"},{"v":61,"label":"Abbruch 61"}],
"sources": L("https://www.sec.gov/Archives/edgar/data/0001783879/000178387926000164/q32026robinhoodexhibit991.htm","Robinhood Q3 2026 (27.10.2026)") + ", " + L("https://www.sec.gov/Archives/edgar/data/0001783879/000178387926000170/q32026robinhoodamendedex991.htm","Q3 2026, korrigierte Fassung") + ", " + L("https://www.financialcontent.com/article/gnwcq-2026-4-28-robinhood-reports-first-quarter-2026-results","Robinhood Q1 2026 (28.4.2026)") + ", " + L("https://investors.robinhood.com/news-releases/news-release-details/robinhood-markets-inc-reports-november-2026-operating-data","Kundendaten November 2026 (10.12.2026)") + ", " + L("https://stockanalysis.com/stocks/hood/financials/","StockAnalysis.com") + ", " + L("https://stockanalysis.com/stocks/hood/statistics/","Statistik (20.12.2026)") + ", " + L("https://stockanalysis.com/stocks/hood/financials/ratios/","Kennzahlen") + ", " + L("https://stockanalysis.com/stocks/hood/financials/cash-flow-statement/","Cashflow") + ", " + L("https://finviz.com/news/409896/robinhood-shares-fall-87-as-q3-revenue-miss-and-crypto-trading-decline-weigh-on-outlook","Finviz: Reaktion auf Q3 (28.10.2026)") + ", " + L("https://stockstory.org/us/stocks/nasdaq/hood/news/earnings/robinhood-nasdaqhood-posts-q3-2026-sales-in-line-with-estimates-but-stock-drops","StockStory: Q3 gegen Erwartung") + ", " + L("https://www.tikr.com/blog/robinhood-is-down-39-in-2026-as-crypto-revenue-halves-weekend-trading-arrives-in-january","TIKR (6.12.2026)") + ", " + L("https://www.trefis.com/stock/hood/articles2/629638/what-will-decide-robinhood-stock-over-the-next-six-months/2026-11-30","Trefis (30.11.2026)") + ", " + L("https://www.cryptotimes.io/2026/09/24/robinhood-ceo-tenev-sells-32-5m-of-hood-stock-as-his-third-2026-disposal/","Crypto Times: Verkäufe Tenev (24.9.2026)") + ", " + L("https://www.insidertrades.com/alerts/nasdaq-hood-insider-buying-and-selling-2026-02-26","InsiderTrades: Verkauf Bhatt") + "."
}
if __name__ == "__main__":
    json.dump(c, open(os.path.join(P, "config", "HOOD.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", sum(r[2] for r in c["Q"]), sum(r[2] for r in c["T"]))
