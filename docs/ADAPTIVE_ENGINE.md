# Adaptive Engine – Konzeption

Ziel: generalisierbares System für individualisierte Trainingsplanung und adaptive Leistungsprogression.

## Prozess
1. Initialisierung: Person, Ziel, Zeitraum, Ausgangsleistung und Randbedingungen.
2. Initialisierungsengine: initialen Trainingsplan generieren.
3. Durchführung: geplante und tatsächliche Leistung, RIR, Tagesform und Ausfälle erfassen.
4. Shadow Mode: Daten sammeln, hypothetische Anpassungen berechnen und protokollieren; aktiven Plan unverändert lassen.
5. Adaptive Engine: nach ausreichender Datenbasis und Validierung kontrolliert aktivieren.
6. Monatliche Erfolgskontrolle: Zielannäherung bewerten und Anpassungsregeln überprüfen.
7. Abschluss: Zielerreichung und Qualität der Engine evaluieren.

## Leitprinzipien
Kalenderrhythmus und Leistungsstufe getrennt führen. Einzelne Ausfälle, längere Unterbrechungen, Über-/Untererfüllung und Tagesform differenziert behandeln. So wenig Eingaben und manuelle Planentscheidungen wie möglich. Anpassungen müssen nachvollziehbar und reversibel sein.

## Offene Spezifikation
Mindestdatenmenge, Gewichtung der Einflussgrößen, Sicherheitsgrenzen, Regeln bei Ausfällen, Qualitätsmetriken, Freigabekriterien für Shadow Mode, gemeinsames Datenmodell, Planrevisionen und Tests. Keine produktive Engine nachgewiesen.
