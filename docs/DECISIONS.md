# Architektur- und Designentscheidungen

1. Web-App als führende Systemdokumentation, native Watch-App als separates Komponenten-Repository.
2. Iron & Gold als gemeinsame Designsprache; gerätespezifische Bedienung.
3. Flexible Übungsreihenfolge, zusätzliche Sätze und Übungen bei Bedarf.
4. Trainingsrhythmus und Leistungsprogression entkoppeln: Ausfall einer Einheit soll nicht automatisch die gesamte Kalenderstruktur verschieben.
5. Semiautomatische Adaption mit minimalen manuellen Entscheidungen; Shadow Mode vor produktiver Anpassung.
6. Lokale Datenhaltung plus authentifizierte Synchronisation und Konflikterkennung; Backups als zusätzliche Wiederherstellungsebene.
7. Code, Dokumentation und Testnachweise gemeinsam versionieren. Öffentliche Dokumentation ohne persönliche Daten oder Zugangsdaten.

Entscheidungen 4–5 beschreiben die Zielarchitektur, keine bereits implementierte Engine.
