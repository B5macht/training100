# Systemarchitektur

Stand 16.12.2026. Web-Code-Basis `35308a01`.

## Ist
- `index.html`: UI, statischer 26-Wochen-Plan, Sitzungsdaten, Auswertungen und lokaler Speicher (localStorage).
- `manifest.json`, `sw.js`, Icons: PWA und Offline-Grundlage.
- `cloud.js`: Authentifizierung, Token-Erneuerung, Supabase-REST-Synchronisation, Revisionen und Konfliktbehandlung.
- `scripts/`, `.github/`: Backup-Infrastruktur; Commit-Historie belegt JSON/CSV, Google Drive, drei Generationen, geplante/manuelle Ausführung und TLS-Härtung. Laufzeitstatus noch zu validieren.
- Native Watch-App: separates lokales SwiftUI-Datenmodell und JSON-Archiv; physische Installation bestätigt. Gemeinsame Synchronisation noch nicht nachgewiesen.

## Soll
Initialisierung → Initialisierungsengine → Trainingsplan → Durchführung (Web/Watch) → Shadow Mode → Adaptive Engine → monatliche Erfolgskontrolle → Rückkopplung. Gemeinsame Sitzungsidentitäten, Datenmodell und nachvollziehbare Planrevisionen sind zu spezifizieren.
