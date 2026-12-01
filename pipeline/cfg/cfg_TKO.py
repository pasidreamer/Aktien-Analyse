import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, P)
from helpers import L, ADW, RSIW, SEAS
c = {
"ticker": "TKO", "name": "TKO Group Holdings", "datum": "1.12.2026", "waehrung": "USD", "land": "USA",
"meta": "TKO Group Holdings, Inc. · NYSE: TKO · Kampfsport und Unterhaltung (UFC, WWE), Sportvermarktung (IMG, On Location, PBR) · New York, USA",
"price": "202.73 $",
"pricemeta": "Schluss 1.12.2026 · 52 Wochen: 170.14 bis 226.94 $ · Allzeithoch: 226.94 $ am 26.2.2026",
"verdict": "TKO besitzt die Kampfsport-Liga UFC und die Wrestling-Show WWE. Das Geld kommt vor allem aus langen Verträgen mit Fernsehsendern und Streamingdiensten. Seit Januar 2026 zeigt Paramount die UFC für deutlich mehr Geld: Im 3. Quartal stieg der UFC-Umsatz um 60 %, der ganze Umsatz um 21 % auf 1.36 Mrd. $ (Zahlen vom 4.11.2026). Die Prognose für 2026 wurde zum zweiten Mal angehoben. Die Aktie fiel vom Allzeithoch 226.94 $ (26.2.) bis 170.14 $ (28.10.) und steht jetzt wieder bei 202.73 $. Qualität hellgrün (67): hohe Betriebsgewinne (Marge vor Abschreibungen 41 %) und viel Free Cashflow, aber die Gewinne laut Rechnungslegung sind wegen der Firmenstruktur kaum vergleichbar und der Aktienrückkauf wird mit neuen Schulden bezahlt. Timing hellgrün (68): Der Kurs bricht gerade nach oben aus einer 23-wöchigen Seitwärtsphase aus. Keine Anlageberatung.",
"about": "TKO entstand im September 2023 aus dem Zusammenschluss von UFC (gemischter Kampfsport) und WWE (Wrestling). Am 28.2.2025 kamen von der Muttergesellschaft Endeavor die Sportvermarkter IMG, On Location (Tickets und VIP-Pakete für Grossanlässe wie die Fussball-WM 2026) und die Rodeo-Liga PBR dazu. Umsatz im 3. Quartal 2026: <b>UFC</b> 519 Mio. $, <b>WWE</b> 399 Mio. $, <b>IMG</b> 391 Mio. $. Der wichtigste Teil sind Medienrechte: Fernsehsender und Streamingdienste zahlen über viele Jahre feste Beträge, um die Kämpfe und Shows zeigen zu dürfen. Die UFC läuft seit Januar 2026 bei Paramount (Skydance), WWE Raw bei Netflix und die grossen WWE-Events seit September 2025 bei ESPN. Neu ist Zuffa Boxing, eine eigene Box-Liga mit über 100 Boxern unter Vertrag. <b>Wichtig zur Firmenstruktur:</b> Die Börsenfirma TKO Group Holdings besitzt nur 38.5 % der eigentlichen Betriebsfirma (TKO OpCo, Stand 30.9.2026). Den Rest halten Endeavor und deren Besitzer Silver Lake. Sie kontrollieren damit die Firma. Chef von TKO ist Ari Emanuel, UFC-Chef Dana White.",
"why": "2025 lag die Aktie lange zwischen 150 und 200 $. Ende 2025 und Anfang 2026 stieg sie auf das Allzeithoch von 226.94 $ (26.2.2026), getrieben vom neuen UFC-Vertrag mit Paramount. Danach fiel sie in mehreren Wellen bis auf 170.14 $ (28.10.2026), rund 25 % tiefer. Gründe laut Berichten: schwache Ticketeinnahmen bei WWE (im 3. Quartal nur 1 grosses Live-Event statt 4), Insider-Verkäufe und Sorgen, dass der Aktienrückkauf mit neuen Schulden bezahlt wird. Am 4.11.2026 kamen die Zahlen zum 3. Quartal: Gewinn pro Aktie 1.33 $ statt erwartet 1.20 $, Umsatz 1.36 Mrd. $ (knapp unter den erwarteten 1.37 Mrd. $), Prognose für 2026 erneut leicht erhöht. Die Aktie stieg von 187.20 $ vor den Zahlen auf 202.73 $ (1.12.). Das Geschäft hat sich verbessert, der Rückgang bis Oktober war eher Stimmung.",
"kpis": [
 ["g","Umsatzwachstum","+21 %","3. Quartal 2026 gegen Vorjahr (1.36 Mrd. $). IMG ist in beiden Quartalen enthalten, das ist also echtes Wachstum. Für ganz 2026 erwartet TKO 5.79 bis 5.83 Mrd. $, rund 23 % mehr als 2025 (4.74 Mrd. $), ein Teil davon wegen IMG, das 2025 erst ab März dabei war."],
 ["g","Marge vor Abschreibungen","41 %","Bereinigter Betriebsgewinn vor Abschreibungen (EBITDA) im 3. Quartal: 556 Mio. $ auf 1.36 Mrd. $ Umsatz. Vorjahr 32 %. EBITDA ist der Gewinn aus dem Geschäft, bevor Zinsen, Steuern und Abschreibungen auf gekaufte Marken abgezogen werden. Laut Rechnungslegung (nach Abschreibungen) liegt die Betriebsmarge bei 21.4 % (12 Monate)."],
 ["w","Gewinn pro Aktie (EPS)","2.85 $","Letzte 12 Monate bis Juni 2026 laut Rechnungslegung. Im 3. Quartal 1.33 $ (Vorjahr 0.47 $). Achtung: Dieser Wert ist wegen der Firmenstruktur verzerrt (siehe KGV)."],
 ["w","ROIC","14.1 %","Kapitalrendite laut Daten der App: Auf 100 $ investiertes Kapital rund 14 $ Gewinn. Mittelmässig, weil in der Bilanz viel Geld für gekaufte Marken (WWE, IMG) steckt."],
 ["g","Free Cashflow","1.67 Mrd. $","Letzte 12 Monate bis Juni 2026, 2025 waren es 1.16 Mrd. $. Das ist das Geld, das nach den Investitionen übrig bleibt. Achtung: In den ersten 9 Monaten 2026 stecken rund 604 Mio. $ Vorauszahlungen für VIP-Pakete der Fussball-WM. Ohne diese lag der Free Cashflow etwa auf Vorjahreshöhe."],
 ["w","Schulden","1.7 × EBITDA","Nettoschulden rund 4.0 Mrd. $ (4.65 Mrd. $ Schulden minus 0.63 Mrd. $ Cash, 30.9.2026). Mit dem erwarteten EBITDA 2026 (rund 2.3 Mrd. $) wären sie in knapp 2 Jahren bezahlt. TKO will den Rest des Rückkaufs (rund 0.94 Mrd. $) vor allem mit neuen Schulden bezahlen."],
 ["r","KGV","71","202.73 $ / 2.85 $. Wirkt sehr teuer, ist aber verzerrt: Die Börsenfirma besitzt nur 38.5 % der Betriebsfirma, der Gewinnanteil von Endeavor/Silver Lake wird herausgerechnet, und hohe Abschreibungen auf gekaufte Marken drücken den Gewinn. Besser vergleichbar: Kurs zu Free Cashflow rund 20 (StockAnalysis, 17.10.2026), also rund 5 % Free-Cashflow-Rendite."],
 ["w","Dividende","1.6 %","0.79 $ pro Quartal, also 3.16 $ pro Jahr. 4 Zahlungen (jeweils Ende März, Juni, September und Dezember). 2025 waren es 2.30 $. Die Dividende ist höher als der Gewinn laut Rechnungslegung, aus dem Free Cashflow aber gut bezahlbar."]
],
"revtitle": "Umsatz pro Quartal (Mrd. $)", "revunit": "Mrd. $", "epsunit": "$",
"revnote": "Alle 4 letzten Quartale lagen über dem Vorjahr: +12 %, +26 %, +18 % und +21 %. Das 1. Quartal 2026 ist wegen IMG (seit 28.2.2025 dabei) aufgebläht. Das 4. Quartal 2024 ist aus Jahres- und Quartalszahlen abgeleitet. Umsatz schwankt mit der Zahl grosser Live-Events pro Quartal.",
"marginnote": "Betriebsgewinn pro 100 $ Umsatz laut Rechnungslegung. 2021 und 2022 nur UFC (sehr profitabel), ab 2023 mit WWE und hohen Kosten für den Zusammenschluss, ab 2025 mit IMG. Seit 2024 steigt die Marge wieder. Die bereinigte EBITDA-Marge lag im 3. Quartal 2026 bei 41 %.",
"finnote": "<b>Hinweis:</b> Umsatz und FCF in Mio. $. 2021 und 2022 nur UFC (vor dem Zusammenschluss mit WWE im September 2023), IMG und On Location ab 28.2.2025. Jahre laut StockAnalysis, letzte 12 Monate bis Juni 2026. EPS laut Rechnungslegung, wegen der Firmenstruktur (Börsenfirma hält nur 38.5 %) schwer vergleichbar. KGV 2024 (1'227) und 2025 (84) nicht aussagekräftig, darum kein eigener Schnitt. ROIC nur für die letzten 12 Monate aus den Daten der App.",
"FIN": [["2021",1032,"+15.8 %","37.9 %","–",430,"–","–"],["2022",1140,"+10.5 %","47.8 %",4.61,489,"–","7.7"],["2023",3225,"+182.8 %","14.9 %",-0.43,172,"–","–"],["2024",4884,"+51.5 %","9.7 %",0.02,467,"–","1'227"],["2025",4735,"−3.1 %","18.8 %",2.26,1159,"–","84.4"],["Letzte 12 Mt.",5302,"+5.1 %","21.4 %",2.85,1672,"14.1 %","71.1"]],
"QREV": [["Q4 24",0.93],["Q1 25",1.27],["Q2 25",1.31],["Q3 25",1.12],["Q4 25",1.04],["Q1 26",1.60],["Q2 26",1.55],["Q3 26",1.36]],
"revdec": 2,
"MARGIN": [["2021",37.9],["2022",47.8],["2023",14.9],["2024",9.7],["2025",18.8],["12 Mt.",21.4]],
"Q": [
 ["Umsatztrend","4 von 4 Quartalen über Vorjahr (+12 %, +26 %, +18 %, +21 %), keine klare Beschleunigung, 1. Quartal durch IMG aufgebläht",12,15],
 ["Wachstumstempo","3. Quartal +21 % mit IMG auf beiden Seiten, Prognose 2026 rund +23 % (teils Zukauf). Treiber UFC-Vertrag mit Paramount",10,10],
 ["Operative Marge","21.4 % laut Rechnungslegung (6 Pkt.), Verlauf durch Zusammenschlüsse verzerrt, seit 2024 steigend (3 Pkt.)",9,15],
 ["Gewinnwachstum (EPS)","3. Quartal 1.33 $ statt 0.47 $, 12 Monate 2.85 $ statt 2.26 $ (2025). Wegen Firmenstruktur verzerrt, Richtung aber klar positiv",10,10],
 ["Free Cashflow","Immer positiv (172 Mio. bis 1.67 Mrd. $), aber 2023 eingebrochen und 2026 durch WM-Vorauszahlungen aufgebläht",6,10],
 ["ROIC","14.1 % laut Daten der App (10 bis 15 %), kein Verlauf verfügbar",6,15],
 ["Schulden","Nettoschulden/EBITDA rund 1.7 (4.0 / 2.3 Mrd. $), steigt wegen schuldenfinanziertem Rückkauf",7,10],
 ["Bewertung vs. eigene Historie","Kein brauchbarer eigener KGV-Schnitt (2024: 1'227, 2025: 84, Firmenstruktur). Daten fehlen: halbe Punkte",7,15]
],
"adwnote": ADW + "Negativ in der Woche: Im Juni 2026 stand die A/D bei rund 173, heute bei 147.8, obwohl der Kurs (202.73 $) etwa gleich hoch ist wie damals. Über die Monate wurde also eher verkauft. Seit dem Tief im Oktober (146.3) dreht sie leicht nach oben.",
"rsiwnote": RSIW + "57, neutral bis leicht positiv. Beim Hoch im Februar 2026 lag er bei 66, beim Tief im Oktober bei 40.",
"addnote": "Positiv im Tag: An den drei Tiefs im Oktober fiel der Kurs leicht (171.19, 170.92 und 170.14 $), die Tages-A/D stieg aber (0.2, 1.4 und 1.9). Das ist eine bullische Divergenz: Käufer haben unten eingesammelt. Seither stieg die A/D bis 7.1 (1.12.), zusammen mit dem Kurs.",
"ind": [
 ["Kurs vs. EMA 50","202.73 &gt; 187.19","202.73 &gt; 187.86","Über der mittelfristigen Linie auf beiden Zeitebenen."],
 ["Kurs vs. EMA 200","202.73 &gt; 188.76","202.73 &gt; 149.15","Über der langfristigen Linie, in der Woche deutlich."],
 ["EMA 50 vs. EMA 200","50 knapp unter 200 (Death Cross am 27.7.2026)","50 über 200 (seit April 2021)","Woche im Aufwärtstrend. Im Tag liegen beide Linien fast gleichauf, ein neues Golden Cross ist nah."],
 ["RSI (14)","64.7","57.3","Tag steigt kräftig, noch nicht überkauft. Woche neutral."],
 ["A/D","steigt seit Oktober, bullische Divergenz an den Tiefs","seit Juni deutlich gefallen, dreht leicht","Tag positiv, Woche negativ."],
 ["Volumen","Ø 20 Tage 1.25 Mio. vs. Ø 100 Tage 1.10 Mio. Aktien","Der Anstieg seit den Zahlen kommt mit etwas mehr Handel als üblich."]
],
"smc": "Im Wochenchart liegt TKO seit Juni 2026 in einer Seitwärtsphase (Range) zwischen 173.07 $ (Wochenschluss 18.10.) und 201.28 $ (Wochenschluss 9.8.), 23 Wochen lang. Das ist eine Umverteilung: Ein Teil der Anleger verkauft, ein anderer sammelt ein. Im Tageschart bildete der Kurs im Oktober einen dreifachen Boden (171.19 $ am 1.10., 170.92 $ am 14.10., 170.14 $ am 28.10.) mit steigender A/D, das spricht für Einsammeln (Akkumulation). Nach den Zahlen brach der Kurs über die Hochs vom Oktober (183.36 $) aus und stieg bis 201.98 $ (11.11.). Das nächste Tief bei 177.56 $ (20.11.) lag höher als die Oktober-Tiefs, und am 1.12. schloss der Kurs mit 202.73 $ über dem letzten Hoch: höhere Hochs und höhere Tiefs im Tageschart, ein Bruch der Struktur nach oben. Bestätigt wäre der Ausbruch aus der Range mit einem Wochenschluss über 201.30 $. Haltestellen darunter: die Tages-EMAs um 187 bis 189 $, dann der Oktober-Boden bei 170 bis 177.60 $. Bricht dieser, liegt die nächste frühere Range bei 140 bis 155 $ (Dezember 2024 bis Januar 2025), darunter das Tief von 133.07 $ (März 2025). Widerstände darüber: die Range von Dezember 2025 bis Februar 2026 (199.63 bis 217.44 $) mit den Hochs vom Juni 2026 (212 bis 218.85 $), dann das Allzeithoch 226.94 $.",
"zones": [
 ["r","226.94 $","Widerstand: Allzeithoch vom 26.2.2026."],
 ["r","212.00–218.90 $","Widerstand: Hochs vom 1.6. (212 $), 12.6. (216.70 $) und 29.6.2026 (218.85 $), obere Hälfte der alten Range Dezember 2025 bis Februar 2026."],
 ["t","203.10 $","<b>Trigger:</b> Tagesschluss über 203.10 $ (Hoch vom 20.8.2026) und Wochenschluss über 201.30 $ (Oberkante der Range seit Juni). Am 1.12. stand der Kurs knapp darunter."],
 ["s","186.30–191.50 $","<b>Kaufzone 1:</b> Tages-EMA 50 und 200 (187.19 und 188.76 $), Wochen-EMA 50 (187.86 $), Tiefs vom 17.11. (186.25 $). Rücksetzer an die Ausbruchszone."],
 ["s","170.10–177.60 $","<b>Kaufzone 2:</b> Dreifacher Boden vom Oktober (170.14 bis 171.19 $), Tief vom 20.11. (177.56 $) und Range-Unterkante (Wochenschluss 173.07 $)."],
 ["r","170.00 $","Abbruch: Wochenschluss unter 170 $, also unter dem Oktober-Boden und der Range. Nächste Haltestelle dann 140 bis 155 $."]
],
"smart": [
 "<b>Insider:</b> Keine Insider-Käufe gefunden. Nick Khan (Präsident, Verwaltungsrat) verkaufte 2026 regelmässig je rund 9'500 Aktien über einen vorab festgelegten Plan (Rule 10b5-1): am 22.1. zu rund 201 $, am 3.3. zu 220.29 $ und am 6.4. zu 198.59 $. Dazu kleine Verkäufe von Finanzchef Shane Kapral (InsiderTrades, Stand April 2026; spätere Daten nicht geprüft).",
 "<b>Kontrolle:</b> Endeavor und Silver Lake halten über die Betriebsfirma 61.5 % und bestimmen die Firma. Kleine Aktionäre haben wenig Mitsprache.",
 "<b>Rückkäufe:</b> Programm bis 3 Mrd. $, davon rund 0.94 Mrd. $ noch offen (4.11.2026). In 12 Monaten bis Juni 2026 kaufte TKO für 1.85 Mrd. $ zurück, rund 6 % des Börsenwerts (App: 30.5 Mrd. $). In den ersten 9 Monaten 2026 rund 1.12 Mrd. $, gleichzeitig 0.93 Mrd. $ neue Kredite. Am 5.11.2026 folgte eine neue Anleihe.",
 "<b>Analysten:</b> 19 Analysten, Kursziel im Schnitt 232.37 $ (Daten der App), MarketBeat zählte im April 13 Kaufen, 5 Halten, 1 Verkaufen."
],
"seasnote": SEAS + "Daten seit 1999 (mit der Geschichte von WWE). Stark sind Dezember (+1.9 %, 64 % positive Jahre) und Januar (+3.2 %, 69 %). Februar +0.9 % (52 %).",
"T": [
 ["Trend Woche (EMA 50/200)","Kurs über beiden, EMA 50 über 200. Die EMA 50 verläuft aber seit Juni flach",18,20],
 ["Trend Tag (EMA 50/200)","Kurs über beiden, aber EMA 50 noch knapp unter EMA 200 (Golden Cross nah)",7,10],
 ["Struktur (SMC)","Dreifacher Boden mit Akkumulation, Bruch nach oben, höheres Tief 177.56 und höheres Hoch 202.73. Ausbruch aus der Wochen-Range noch nicht bestätigt, Kurs nicht im Discount",16,20],
 ["RSI Tag/Woche","Tag 64.7 steigend, Woche 57 ohne Signal",8,15],
 ["A/D Tag/Woche","Tag mit bullischer Divergenz an den Oktober-Tiefs, Woche seit Juni klar gefallen",11,20],
 ["Smart Money","Start 3, grosser Rückkauf (+3), gehäufte Verkäufe von Nick Khan (−3), keine Käufe",3,10],
 ["Saisonalität","Dezember 64 %, Januar 69 % positive Jahre",5,5]
],
"pro": [
 "Neuer UFC-Vertrag mit Paramount seit Januar 2026: UFC-Medienrechte im 3. Quartal 333 statt 201 Mio. $, UFC-Umsatz +60 %, UFC-EBITDA +72 %.",
 "Hohe Marge vor Abschreibungen (41 % im 3. Quartal) und planbare Einnahmen aus langen Medienverträgen (Paramount, Netflix, ESPN).",
 "Prognose 2026 zweimal angehoben: Umsatz jetzt 5.79 bis 5.83 Mrd. $, EBITDA 2.295 bis 2.315 Mrd. $ (Februar: 2.24 bis 2.29).",
 "Neue Wachstumsfelder: Zuffa Boxing (über 100 Boxer, Kampf Fury gegen Joshua im Dezember bei Netflix), On Location mit der Fussball-WM 2026 (rund 90 Mio. $ EBITDA statt 75 geplant).",
 "Kursstruktur dreht nach oben: dreifacher Boden mit Akkumulation im Oktober, Ausbruch nach den Zahlen. Fairer Wert der App rund 264 $."
],
"con": [
 "Kontrolle durch Endeavor und Silver Lake (61.5 % der Betriebsfirma). Die Interessen der grossen Besitzer gehen vor.",
 "Rückkauf wird mit neuen Schulden bezahlt. Die Nettoschulden steigen, obwohl das Geld aus dem Geschäft für Rückkäufe reichen würde.",
 "WWE schwächelt: Umsatz −1 % im 3. Quartal, schwache Ticketeinnahmen, nur 1 grosses Live-Event statt 4.",
 "Gewinn laut Rechnungslegung verzerrt (KGV 71, Dividende höher als dieser Gewinn). Die Zahl der Aktien stieg wegen der IMG-Übernahme stark (App: +32.6 % pro Jahr).",
 "Free Cashflow 2026 durch WM-Vorauszahlungen (rund 604 Mio. $) aufgebläht. Wochen-A/D seit Juni klar gefallen. Insider verkaufen nur."
],
"todo": [
 ["t","Beobachten","Alarm bei 191.50 $ (Kaufzone 1) und 203.10 $ (Trigger). Wochenschluss Freitag: über 201.30 $?"],
 ["s","Timing grün","Wochenschluss über 201.30 $ mit steigender Wochen-A/D, oder Rücksetzer in 186.30 bis 191.50 $, der hält. Fundamental: UFC-Wachstum bleibt hoch, WWE-Umsatz wieder über Vorjahr, Schulden steigen nicht über 2 × EBITDA."],
 ["r","Abbruch","Wochenschluss unter 170 $."],
 ["","Nächste Zahlen","4. Quartal und Jahr 2026: Termin noch nicht bestätigt, üblicherweise Ende Februar. Vorher: Boxkampf Fury gegen Joshua (Dezember 2026, Netflix)."]
],
"bands": [{"from":212,"to":218.9,"type":"res"},{"from":186.3,"to":191.5,"type":"sup"},{"from":170.1,"to":177.6,"type":"sup"}],
"refs": [{"v":203.1,"label":"Trigger 203.10"},{"v":226.94,"label":"Allzeithoch 226.94"}],
"sources": L("https://www.sec.gov/Archives/edgar/data/0001973266/000119312526447231/tko-ex99_1.htm","TKO: Zahlen 3. Quartal 2026 (4.11.2026)") + ", " + L("https://www.sec.gov/Archives/edgar/data/0001973266/000119312526330561/tko-ex99_1.htm","TKO: Zahlen 2. Quartal 2026") + ", " + L("https://stockanalysis.com/stocks/tko/financials/","StockAnalysis.com (TKO)") + " (Finanzen, Cashflow, Stand 17.10.2026), " + L("https://walnutinvest.com/stocks/tko/earnings","Walnut: Quartalsumsätze") + ", " + L("https://finviz.com/news/416418/tkos-22-eps-beat-rides-ufcs-skydance-step-up-but-soft-wwe-gates-and-a-debt-funded-buyback-temper-the-second-guidance-raise","Finviz: Erwartungen und Rückkauf (November 2026)") + ", " + L("https://www.marketbeat.com/instant-alerts/transcript-tko-group-q3-earnings-call-highlights-2026-11-08/","MarketBeat: Telefonkonferenz 3. Quartal") + ", " + L("https://www.insidertrades.com/alerts/nyse-tko-insider-buying-and-selling-2026-04-08","InsiderTrades: Insider-Verkäufe") + ". Branchenvergleich der App: Note 2.4 von 5, fairer Wert rund 264 $ (36 % über dem Scan-Kurs von 193.70 $), Unsicherheit sehr hoch, Analysten-Kursziel 232.37 $. Ampeln der App für alle Firmen (30.11.): Qualität 44, Timing 72."
}
if __name__ == "__main__":
    json.dump(c, open(os.path.join(P, "config", "TKO.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", sum(r[2] for r in c["Q"]), sum(r[2] for r in c["T"]))
