# Projektanweisungen – AI-Notation-Studio

1. Vor Entwicklungsarbeiten die [zentralen Standards](https://github.com/wibem1/AI-Development-Standards/blob/main/DEVELOPMENT_STANDARDS.md) lesen.
2. Hier `PROJECT_STATE.md`, `README.md` sowie einschlägige vorhandene Issues, TODOs und Dokumentation lesen; bestehende Projektregeln bleiben gültig.
3. Den aktuellen Quell-/Teststand verifizieren, **nur eine kleine Aufgabe** bearbeiten, geeignet testen, anschließend Code und Projektgedächtnis sichern.
4. Keine neuen Releases ohne tatsächliche Integrationstests; keine unnötigen Builds, kostenpflichtigen APIs oder Retry-Schleifen.
5. Bei jeder Änderung eine neue App-Versionsnummer vergeben und über den bestehenden Updateweg auf `main` bereitstellen. Bereits veröffentlichte versionierte App-Dateien unverändert erhalten. Benutzeranweisung vom 24.10.2026.

6. Bei jeder konkreten Erstellung oder manuellen Bearbeitung einer MuseScore-Partitur zuerst [MUSESCORE-MSCX-EDITING.md](MUSESCORE-MSCX-EDITING.md) lesen und die dokumentierte MSCX-Struktur sowie native Prüfung beachten.
7. Bei Aufträgen zu **illustrierten Partituren** zusätzlich [ILLUSTRATED-SCORES-WORKFLOW.md](ILLUSTRATED-SCORES-WORKFLOW.md) vollständig lesen. Für den bestätigten Märchenbuch-Stil: **jede Szene auf neuer Seite; großes Bild mit weichen Rändern links, zurückhaltende typografische Gestaltung rechts und echte Notensysteme in voller Breite darunter**. Die frühere Zentrierung ist nur eine alternative Bildanordnung. Pflicht: Ergebnis als echtes MuseScore-PDF visuell prüfen; die generische Layoutautomatisierung ist noch experimentell.

8. Bei fehlender lokaler MuseScore-Laufzeit den in ILLUSTRATED-SCORES-WORKFLOW.md dokumentierten AppImage-/GitHub-Actions-Ausweichweg prüfen. Ohne konkreten nativen PDF-Export und Sichtkontrolle keine Layoutfreigabe behaupten.

9. **Alle echten MuseScore-Partituraufträge (auch ohne Illustrationen):** geschützte Verarbeitung über [MuseScore-Processing](https://github.com/wibem1/MuseScore-Processing), dort AGENTS.md und PROJECT_STATE.md lesen. AI-Notation-Studio bleibt öffentlich für die Updatefunktion. Keine unveröffentlichten Werkdaten in diesem Repository. Native Prüfung und visuelle Kontrolle vor Freigabe bleiben Pflicht.
