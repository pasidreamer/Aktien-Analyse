import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, P)
from helpers import L, ADW, RSIW, SEAS
c = {
"ticker": "TSM", "name": "TSMC (Taiwan Semiconductor)", "datum": "01.12.2026", "waehrung": "USD", "land": "Taiwan",
"meta": "Taiwan Semiconductor Manufacturing Company · NYSE: TSM (ADR, 1 ADR = 5 Aktien), Heimatbörse Taipeh 2330.TW · Auftragsfertiger für Chips (Foundry) · Hsinchu, Taiwan",
"price": "378.32 $",
"pricemeta": "Schluss 01.12.2026 · 52 Wochen: 275.08 – 487.47 $ · Allzeithoch: 487.47 $ am 5.10.2026",
"verdict": "TSMC baut die Chips für Nvidia, Apple, AMD und fast alle anderen grossen Chipfirmen. Das Geschäft läuft so stark wie nie: Im 3. Quartal 2026 stieg der Umsatz auf 46.72 Mrd. $ (+41 %, über der eigenen Prognose von 44.6 bis 45.8 Mrd. $), der Gewinn pro Aktie um 68.7 %. Für das 4. Quartal erwartet TSMC 52.3 bis 54.3 Mrd. $, für das ganze Jahr 2026 rund 44 % Wachstum in Dollar. Der Oktober-Umsatz lag 59.7 % über dem Vorjahr. Trotzdem fiel die Aktie vom Hoch bei 487.47 $ (5.10.) bis auf 318.48 $ (20.11.), also um 35 %. Gründe sind Angst vor einer KI-Blase, ein Ausverkauf bei Chipaktien nach den US-Zwischenwahlen (5.11.: −10.8 %) und der überraschende Rücktritt von Nvidia-Chef Jensen Huang (11.11.). Seither hat sich der Kurs um 19 % erholt. Qualität grün (88): Weltspitze bei Marge, Kapitalrendite und Wachstum, mehr Cash als Schulden. Timing orange (43): Wochen- und Tagesstruktur sind nach unten gebrochen, die Verkäufer haben noch nicht aufgegeben. Der Termin der nächsten Zahlen ist noch nicht bestätigt (üblich ist Mitte Januar). Keine Anlageberatung.",
"about": "TSMC wurde 1987 von Morris Chang in Taiwan gegründet und erfand das Modell des reinen Auftragsfertigers (Foundry): TSMC entwirft keine eigenen Chips, sondern stellt sie für andere her. Chef ist C.C. Wei. Kunden sind unter anderem Nvidia, Apple, AMD, Broadcom und Qualcomm. Bei den modernsten Chips hat TSMC kaum Konkurrenz (Samsung und Intel liegen technisch zurück). Die Chips für KI-Rechenzentren (HPC) sind der grösste Bereich. Die neueste Technik heisst <b>N2</b> (2 Nanometer): Sie brachte im 2. Quartal 2026 erst 3 % des Wafer-Umsatzes, im 3. Quartal schon 8 %. Chips mit 7 nm und kleiner machten im 2. Quartal 77 % aus. Wichtig ist auch <b>CoWoS</b>, eine Verpackungstechnik, die mehrere Chips und Speicher zu einem KI-Prozessor verbindet. Hier ist TSMC seit Jahren ausverkauft. Gefertigt wird vor allem in Taiwan, neue Fabriken entstehen in Arizona (USA), Kumamoto (Japan) und Dresden (Deutschland). An der NYSE handelst du ein ADR: ein Zertifikat, das 5 Taiwan-Aktien vertritt, in Dollar.",
"why": "2026 stieg die Aktie von 319.61 $ (Ende 2025) bis auf 487.47 $ am 5.10.2026. Am 15.10. meldete TSMC Rekordzahlen (Umsatz 46.72 Mrd. $, Gewinn pro Aktie +68.7 %), die Bruttomarge fiel aber von 67.7 % auf 66.4 % und die operative Marge von 60.3 % auf 58.7 %. Die Aktie fiel trotzdem, weil die ganze Chipbranche unter Druck kam (Angst, dass die KI-Investitionen zu hoch sind). Am 5.11. verlor die ADR 10.8 %, nachdem die Demokraten bei den US-Zwischenwahlen gewonnen hatten und Chipaktien weltweit einbrachen. In Taipeh eröffnete TSMC am Limit nach unten. Am 11.11. trat Nvidia-Chef Jensen Huang zurück (Nvidia-Meldung an die SEC). Nvidia ist einer der wichtigsten Kunden. Am 20.11. fiel die ADR erneut um 9.5 % auf 318.71 $ (Schluss) mitten in einem breiten Ausverkauf von KI-Aktien. Das Geschäft selbst ist bis zum letzten Bericht nicht schlechter geworden: Der Oktober-Umsatz (586.9 Mrd. NT$, +59.7 %) war ein Rekord für 2026. Es ist vor allem eine Frage der Stimmung und der Bewertung der ganzen KI-Branche.",
"kpis": [
 ["g","Umsatzwachstum","+36 %","Letzte 12 Monate (Oktober 2025 bis September 2026) 4'945 Mrd. NT$ (Taiwan-Dollar) gegenüber 3'631 Mrd. NT$ ein Jahr davor (eigene Rechnung). Im 3. Quartal 2026 +50.9 % in NT$ und +41.2 % in Dollar. Für das ganze Jahr 2026 erwartet TSMC rund +44 % in Dollar."],
 ["g","Operative Marge","58.7 %","Von 100 $ Umsatz bleiben im 3. Quartal 2026 58.70 $ Betriebsgewinn. Das ist Weltspitze für einen Hersteller. 2021 waren es 40.95 %. Im 2. Quartal waren es 60.3 %, für das 4. Quartal erwartet TSMC 56.5 bis 58.5 %."],
 ["g","Gewinn pro Aktie (EPS)","98.26 NT$","Summe der letzten 4 Quartale pro Taiwan-Aktie (19.50 + 22.08 + 27.25 + 29.43 NT$). Pro ADR das Fünffache, im 3. Quartal 4.60 $. Im 3. Quartal +68.7 % gegenüber dem Vorjahr."],
 ["g","ROIC","37 %","Auf 100 $ investiertes Kapital rund 37 $ Gewinn (App-Daten). Sehr gut, obwohl TSMC jedes Jahr riesige Summen in neue Fabriken steckt."],
 ["g","Free Cashflow","476.6 Mrd. NT$","Im 3. Quartal 2026, ein Rekord (Vorjahr 139.4 Mrd. NT$). Das ist das Geld, das nach den Investitionen übrig bleibt. Allein im 3. Quartal investierte TSMC 443.2 Mrd. NT$ in Fabriken. 2025: 1'002.6 Mrd. NT$."],
 ["g","Schulden","Netto-Cash","Bargeld und Wertschriften 4'017 Mrd. NT$, langfristige Schulden nur 818 Mrd. NT$. TSMC hat also rund 3'200 Mrd. NT$ mehr Geld als Schulden."],
 ["w","KGV","24.6","Du zahlst rund 25 Jahresgewinne (eigene Rechnung: 98.26 NT$ × 5 = 491.3 NT$ pro ADR, umgerechnet mit 31.98 NT$ pro $ aus den Zahlen zum 3. Quartal = 15.36 $; 378.32 / 15.36). Mit dem erwarteten Gewinn 2027 rund 14.6 (MarketScreener). Einen geprüften eigenen 5-Jahres-Schnitt habe ich nicht."],
 ["w","Dividende","1.2 %","7.00 NT$ pro Aktie und Quartal, also 35 NT$ pro ADR (zuletzt rund 1.11 $). Hochgerechnet rund 4.44 $ im Jahr. Nächster Ex-Tag für ADR: 10.12.2026, Zahltag 7.1.2027. Taiwan zieht Quellensteuer ab."]
],
"revtitle": "Umsatz pro Quartal (Mrd. NT$)", "revunit": "Mrd. NT$", "epsunit": "NT$",
"revnote": "TSMC berichtet in Taiwan-Dollar (NT$). Alle 4 letzten Quartale lagen klar über dem Vorjahr: +20.5 %, +35.1 %, +36.0 % und +50.9 %. Das Wachstum beschleunigt sich. In Dollar: 3. Quartal 2026 46.72 Mrd. $ (+41.2 %), Prognose 4. Quartal 52.3 bis 54.3 Mrd. $.",
"marginnote": "Betriebsgewinn pro 100 Einheiten Umsatz. 2023 sank die Marge, weil die Chipbranche eine Flaute hatte (Umsatz −4.5 %). Seither steigt sie Jahr für Jahr, getrieben von KI-Chips mit hohen Preisen. Letzter Balken: 3. Quartal 2026.",
"finnote": "<b>Hinweis:</b> Umsatz und Free Cashflow in Mrd. NT$ (Taiwan-Dollar, 1 $ entsprach im 3. Quartal 2026 rund 31.98 NT$). EPS pro Taiwan-Aktie in NT$, ein ADR sind 5 Aktien. Jahre 2021 bis 2025 laut MarketScreener, Quartale laut TSMC. Letzte 12 Monate: Oktober 2025 bis September 2026, eigene Rechnung aus den Quartalen. ROIC laut App-Daten, für frühere Jahre nicht geprüft. KGV früherer Jahre nicht geprüft, darum leer.",
"FIN": [["2021",1587.4,"–","41.0 %",23.01,273.0,"–","–"],["2022",2263.9,"+42.6 %","49.5 %",39.20,527.9,"–","–"],["2023",2161.7,"−4.5 %","42.6 %",32.34,292.2,"–","–"],["2024",2894.3,"+33.9 %","45.7 %",45.25,870.2,"–","–"],["2025",3809.1,"+31.6 %","50.8 %",66.25,1002.6,"–","–"],["Letzte 12 Mt.",4944.8,"+36.2 %","–",98.26,"–","37.3 %","24.6"]],
"QREV": [["Q4 24",868.5],["Q1 25",839.3],["Q2 25",933.8],["Q3 25",989.9],["Q4 25",1046.1],["Q1 26",1134.1],["Q2 26",1270.4],["Q3 26",1494.2]],
"revdec": 0,
"MARGIN": [["2021",41.0],["2022",49.5],["2023",42.6],["2024",45.7],["2025",50.8],["Q3 26",58.7]],
"Q": [
 ["Umsatztrend","4 von 4 Quartalen über Vorjahr (+20.5 %, +35.1 %, +36.0 %, +50.9 % in NT$), das Wachstum beschleunigt sich",15,15],
 ["Wachstumstempo","Letzte 12 Monate +36.2 %, Ziel 2026 rund +44 % in Dollar",10,10],
 ["Operative Marge","58.7 % im 3. Quartal (9 Pkt.), steigend von 40.95 % (2021) über 50.83 % (2025) (6 Pkt.)",15,15],
 ["Gewinnwachstum (EPS)","Von 32.34 NT$ (2023) auf 66.25 NT$ (2025), im 3. Quartal 2026 +68.7 %",10,10],
 ["Free Cashflow","Immer positiv, aber schwankend wegen der Bauphasen: 2023 fast halbiert (292 statt 528 Mrd. NT$), seither stark gestiegen",6,10],
 ["ROIC","37.3 % laut App-Daten, über 30 %",15,15],
 ["Schulden","Netto-Cash: rund 3'200 Mrd. NT$ mehr Geld als Schulden",10,10],
 ["Bewertung vs. eigene Historie","Daten fehlen: KGV heute 24.6, ein geprüfter eigener 5-Jahres-Schnitt liegt nicht vor. Halbe Punkte",7,15]
],
"adwnote": ADW + "Negativ in der Woche: Die Wochen-A/D erreichte im Mai 2026 rund 642 und Ende September 613. Seither fällt sie mit dem Kurs auf 331 und liegt deutlich unter dem Sommertief (404). Beim Absturz wurde also mit viel Volumen verkauft.",
"rsiwnote": RSIW + "46, neutral. Am 20.11. noch 34, im Juni 2026 bei 79 (überkauft).",
"addnote": "Die Tages-A/D fiel vom Hoch am 5.10. (132) bis auf −35.6 am 23.11. Seither steigt sie leicht auf 1.5. Beim Tief vom 20.11. (318.48 $) stand sie bei −8.8, beim etwas höheren Tief vom 25.11. (321.10 $) bei −13.0. Eine echte Bodenbildung zeigt die A/D noch nicht, der Verkaufsdruck lässt aber nach.",
"ind": [
 ["Kurs vs. EMA 50","378.32 &lt; 397.40","378.32 &gt; 377.77","Im Tageschart unter der mittelfristigen Linie, in der Woche genau darauf (Wochenschluss 23.11. noch darunter)."],
 ["Kurs vs. EMA 200","378.32 &lt; 391.19","378.32 &gt; 253.05","Im Tageschart unter der langfristigen Linie, in der Woche klar darüber."],
 ["EMA 50 vs. EMA 200","50 über 200 (Golden Cross am 12.6.2025)","50 über 200 (seit Dezember 2016)","Beide noch im Aufwärtstrend, die Tages-EMA 50 fällt aber seit Ende Oktober."],
 ["RSI (14)","49.1","46.4","Tag am 20.11. bei 28.3 überverkauft, jetzt neutral. Kleine positive Divergenz: Tief am 20.11. tiefer als am 5.11., RSI aber höher (28.3 statt 26.4)."],
 ["A/D","seit 23.11. leicht steigend","fällt seit Mai mit dem Kurs","Woche klar negativ, Tag zeigt erste Entlastung."],
 ["Volumen","Ø 20 Tage 19.1 Mio. vs. Ø 100 Tage 13.1 Mio. ADR","Der Absturz kam mit rund 46 % mehr Handel als üblich. Das passt zu echtem Verkaufsdruck."]
],
"smc": "Im Wochenchart lief TSMC seit April 2025 in einer klaren Aufwärtsstruktur: Tiefs bei 134.25 $ (April 2025), 223.70 $ (August 2025), 266.82 $ (November 2025), 313.80 $ (März 2026) und 372.72 $ (Juli 2026), Hochs bei 390.21 $ (Februar), 479.00 $ (Juni) und 487.47 $ (5.10.2026). In der Woche vom 16.11. fiel der Kurs unter das letzte höhere Tief von 372.72 $ (Schluss 318.71 $). Das ist ein Bruch der Struktur nach unten. Im Tageschart sind die Hochs (440.88 $ am 28.10., 416.80 $ am 11.11., 386.90 $ am 23.11.) und die Tiefs (351.19 $ am 5.11., 318.48 $ am 20.11.) tiefer geworden. Am 25.11. hielt das Tief bei 321.10 $, knapp über dem 20.11.: Das könnte ein doppelter Boden werden, bestätigt ist er erst mit einem Tagesschluss über 386.90 $. Die Hälfte des Anstiegs von 313.80 auf 487.47 $ liegt bei 400.60 $: Der Kurs steht im günstigen Bereich (Discount). <b>Haltestellen darunter</b> (aus den Strukturdaten der App): die Umverteilungs-Range vom 15.9. bis 22.12.2025 (14 Wochen) zwischen 273.36 und 302.84 $, danach die Range vom 16.6. bis 25.8.2025 (11 Wochen) zwischen 228.57 und 245.60 $. <b>Widerstand darüber</b>: die Range vom 15.6. bis 7.9.2026 (13 Wochen) zwischen 398.37 und 434.67 $ mit dem Hoch vom 11.11. (416.80 $).",
"zones": [
 ["r","398.40–434.70 $","Widerstand: frühere Range vom Sommer 2026 (15.6. bis 7.9.) mit dem Hoch vom 11.11. (416.80 $). Darüber das Allzeithoch 487.47 $."],
 ["r","386.90–397.40 $","Widerstand: Hoch vom 23.11. (386.90 $), Tages-EMA 200 (391.19 $) und Tages-EMA 50 (397.40 $)."],
 ["t","386.90 $","<b>Trigger:</b> Tagesschluss über 386.90 $ (letztes tieferes Hoch vom 23.11.), am besten mit steigender Tages-A/D. Eine starke Bestätigung wäre ein Wochenschluss über 416.80 $."],
 ["s","318.50–331.90 $","<b>Kaufzone 1:</b> Doppeltief vom 20.11. (318.48 $) und 25.11. (321.10 $), dazu das Tief vom 9.3.2026 (331.92 $)."],
 ["s","273.40–302.80 $","<b>Kaufzone 2:</b> Umverteilungs-Range vom 15.9. bis 22.12.2025 (273.36 bis 302.84 $) und 52-Wochen-Tief (275.08 $). Der 61.8-%-Rücklauf des ganzen Anstiegs seit April 2025 liegt bei 269 $."],
 ["r","313.80 $","Abbruch: Wochenschluss unter 313.80 $, dem höheren Wochentief vom 30.3.2026. Dann wäre auch das Doppeltief gebrochen."]
],
"smart": [
 "<b>Insider:</b> TSMC ist eine Firma aus Taiwan. Insider melden dort nach taiwanischen Regeln, US-Daten wie bei amerikanischen Firmen gibt es nicht. Für die letzten 6 Monate fand ich keine gemeldeten freien Käufe am Markt (nicht vollständig prüfbar).",
 "<b>Rückkäufe:</b> TSMC kauft kaum eigene Aktien zurück. Die Zahl der Aktien bleibt gleich (App-Daten: 0.0 % pro Jahr). Das Geld fliesst in Fabriken und in die Dividende.",
 "<b>Analysten:</b> 20 Analysten, Urteil «Stark kaufen», Kursziel im Schnitt 586.69 $ (App-Daten, Stand Ende November). Die Gewinnschätzungen für das laufende Jahr stiegen in 90 Tagen um 3.6 %.",
 "<b>App-Ampel:</b> Laut App-Ampel für alle Firmen (30.11.): «Gewinnschätzungen steigen», Struktur «Test eines Strukturtiefs»."
],
"seasnote": SEAS + "Daten seit 1997. Stark sind Januar (+6.0 %, 68 % positive Jahre) und September (+5.2 %, 76 %). Schwach ist Juni (−0.9 %, 45 %). Dezember +2.0 % (60 %), Januar +6.0 % (68 %), Februar +0.8 % (55 %). Für November zählt die Datei nur 10 Jahre.",
"T": [
 ["Trend Woche (EMA 50/200)","Kurs genau auf der EMA 50 (378.32 zu 377.77), klar über der EMA 200, EMA 50 über 200: Rücksetzer im Aufwärtstrend",13,20],
 ["Trend Tag (EMA 50/200)","Kurs unter EMA 50 (397.40) und EMA 200 (391.19), die EMA 50 liegt aber noch über der EMA 200",3,10],
 ["Struktur (SMC)","Bruch nach unten in Woche und Tag (tiefere Hochs und Tiefs). Erst ein möglicher doppelter Boden bei 318 bis 321 $, Kurs im Discount",4,20],
 ["RSI Tag/Woche","Tag: kleine positive Divergenz (Tief 20.11. tiefer, RSI 28.3 statt 26.4) und Drehung aus der Überverkauft-Zone auf 49. Woche 46 neutral",11,15],
 ["A/D Tag/Woche","Woche fällt deutlich mit dem Kurs, Tag fiel ebenfalls und dreht erst leicht",4,20],
 ["Smart Money","Start 3. Keine gemeldeten Insider-Käufe, kein grosser Rückkauf",3,10],
 ["Saisonalität","Dezember 60 %, Januar 68 %, Februar 55 % positive Jahre, im Schnitt klar positiv",5,5]
],
"pro": [
 "Rekordwachstum: 3. Quartal 2026 Umsatz 46.72 Mrd. $ (über der eigenen Prognose von 44.6 bis 45.8 Mrd. $), Gewinn pro Aktie +68.7 %. Prognose 4. Quartal 52.3 bis 54.3 Mrd. $, ganzes Jahr 2026 rund +44 % in Dollar. Oktober-Umsatz +59.7 %.",
 "Fast ein Monopol bei den modernsten Chips. Die neue N2-Technik bringt schon 8 % des Wafer-Umsatzes. Laut Chef C.C. Wei übersteigt die KI-Nachfrage weiterhin das Angebot.",
 "Weltspitze bei Marge (58.7 % im 3. Quartal) und Kapitalrendite (37 % laut App-Daten). Rund 3'200 Mrd. NT$ mehr Geld als Schulden. Free Cashflow im 3. Quartal 476.6 Mrd. NT$.",
 "Nach dem Absturz um bis zu 35 % ist die Aktie mit rund 14.6-mal dem erwarteten Gewinn 2027 (MarketScreener) nicht mehr teuer. Analysten-Kursziel im Schnitt 586.69 $ (App-Daten).",
 "Fabriken in den USA, Japan und Deutschland verringern das Risiko, dass alles in Taiwan steht. Das Handelsabkommen USA-Taiwan vom Januar 2026 senkte die Zölle von 20 auf 15 %."
],
"con": [
 "Klumpenrisiko Taiwan: Ein Konflikt mit China oder eine Blockade würde TSMC direkt treffen. Dieses Risiko lässt sich nicht wegrechnen.",
 "Hängt stark am KI-Boom: Kürzen Nvidia und die grossen Cloud-Firmen ihre Investitionen, sinken Umsatz und Auslastung. Genau diese Angst hat den Kurs seit Oktober gedrückt.",
 "Die Bruttomarge sinkt leicht (67.7 % auf 66.4 %, Prognose 4. Quartal 65 bis 67 %), weil die Fabriken im Ausland teurer sind und N2 am Anfang weniger abwirft.",
 "Sehr hohe Investitionen (Plan 2026 laut Januar-Meldung 56 Mrd. $, allein im 3. Quartal 443.2 Mrd. NT$). Fällt die Nachfrage, stehen teure Fabriken leer.",
 "Politik: US-Zölle und Exportregeln für Chips nach China können sich rasch ändern. Nach den Zwischenwahlen vom November ist die US-Politik unsicherer. Quellensteuer aus Taiwan auf die Dividende."
],
"todo": [
 ["t","Beobachten","Alarm bei 331.90 $ (Oberkante Kaufzone 1), 386.90 $ (Trigger) und 416.80 $ (Bestätigung)."],
 ["s","Timing grün","Tagesschluss über 386.90 $ mit steigender Tages-A/D, danach ein höheres Tief über 321 $. Oder ein Rücksetzer in 318.50 bis 331.90 $, der hält. Fundamental: November-Umsatz am 10.12.2026 und Zahlen zum 4. Quartal im Rahmen von 52.3 bis 54.3 Mrd. $, dazu ein Investitionsbudget 2027, das die KI-Nachfrage bestätigt."],
 ["r","Abbruch","Wochenschluss unter 313.80 $."],
 ["","Nächste Zahlen","Monatsumsatz November: um den 10.12.2026. Zahlen zum 4. Quartal und Ausblick 2027: Termin noch nicht bestätigt, üblich ist Mitte Januar. Dividende: Ex-Tag ADR 10.12.2026, Zahltag 7.1.2027."]
],
"bands": [{"from":398.4,"to":434.7,"type":"res"},{"from":386.9,"to":397.4,"type":"res"},{"from":318.5,"to":331.9,"type":"sup"},{"from":273.4,"to":302.8,"type":"sup"}],
"refs": [{"v":386.9,"label":"Trigger 386.90"}],
"sources": L("https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm","TSMC: Zahlen 3. Quartal 2026 und Prognose (SEC, 15.10.2026)") + ", " + L("https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26presentatione.htm","TSMC: Präsentation 3. Quartal 2026") + ", " + L("https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000451/a2q26e_withguidancexfinal.htm","TSMC: Zahlen 2. Quartal 2026 (16.7.2026)") + ", " + L("https://www.marketscreener.com/quote/stock/TSMC-TAIWAN-SEMICONDUCTOR-6492349/finances/","MarketScreener: Jahreszahlen und Schätzungen") + ", " + L("https://pr.tsmc.com/english/news/3332","TSMC: Dividende 7 NT$") + ", " + L("https://pr.tsmc.com/english/news/3311","TSMC: Verwaltungsrat und Dividende") + ", " + L("https://investor.cld.tsmc.com/english/dividends/1q26","TSMC: Dividendentermine") + ", " + L("https://456xresearch.substack.com/p/tsmc-q3-2026-in-depth-467b-revenue","N2-Anteil 8 % im 3. Quartal") + ", " + L("https://fourweekmba.com/ai-tsmcs-october-sales-jump-59-7-to-a-2026-high-of-nt586-9b/","Oktober-Umsatz 586.9 Mrd. NT$") + ", " + L("https://www.heygotrade.com/en/news/tsmc-tsm-stock-news-november-6-2026/","Kurssturz 5.11.2026") + ", " + L("https://www.tikr.com/blog/tsmc-sinks-10-umc-down-16-as-chip-rout-deepens-after-democrats-midterm-wins","TIKR: Chip-Absturz nach den Zwischenwahlen") + ", " + L("https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm","Nvidia: Wechsel an der Spitze (11.11.2026)") + ", " + L("https://datacenterdynamics.com/en/news/tsmc-announces-2026-capex-spend-of-56bn-after-posting-eighth-consecutive-quarter-of-growth/","Investitionen 2026") + ", " + L("https://www.trendforce.com/news/2026/01/16/news-taiwan-u-s-trade-deal-cuts-tariffs-from-20-to-15-secures-250b-investment-with-tsmc-at-center/","Handelsabkommen USA-Taiwan (16.1.2026)") + ". Branchenvergleich der App: Note 3.2 von 5 (Rang 94 von 180), fairer Wert rund 307 $ (13 % unter dem Kurs vom 23.11.), Unsicherheit hoch. Das KGV-Modell der App rechnet mit einem falschen historischen KGV (5.2) und zählt darum nicht. Ampeln der App für alle Firmen (30.11.): Qualität 65, Timing 44. ROIC, Analysten-Kursziel und Free-Cashflow-Quote: App-Daten."
}
if __name__ == "__main__":
    json.dump(c, open(os.path.join(P, "config", "TSM.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", sum(r[2] for r in c["Q"]), sum(r[2] for r in c["T"]))
