# Validierung

Code-Inspektion am 16.12.2026: Web-Plan, lokale Persistenz, Volumenanalyse und Cloud-Sync-Logik vorhanden. Watch-Installation und Icon durch Anwender bestätigt. Keine vollständige automatisierte Testausführung in dieser Dokumentationsphase.

## Offene Tests
- Web: Entwurf, Abschluss, Ausfall, Zusatzsatz/-übung, Soll-/Ist-Volumen, Offline-Wiederaufnahme.
- Cloud: Anmeldung, Token-Erneuerung, Revisionenkonflikte, Mehrgeräte-Sync, Zugriffstrennung.
- Backup: Workflow-Ausführung, Integrität von JSON/CSV, drei Generationen, Wiederherstellung, TLS-Verifikation.
- Watch: vollständige Sitzung, lokale Persistenz, Eingabegrenzen und flexible Reihenfolge.
- Integration: gemeinsame Sitzungsidentität, bidirektionaler Abgleich und Konflikte.
- Adaptive Engine: Shadow-Mode-Replay, Grenzfälle, Freigabekriterien und monatliche Evaluation.
