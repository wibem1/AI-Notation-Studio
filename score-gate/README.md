# Native Partitur-Freigabe 1.0.0 — Pilot
Für jeden Auftrag zur Erstellung/Bearbeitung einer MSCZ, auch ohne Illustrationen. Einstieg: AGENTS.md und MUSESCORE-MSCX-EDITING.md; der AppImage-Ausweichweg steht in ILLUSTRATED-SCORES-WORKFLOW.md. Keine App-Veröffentlichung.

## Ablauf
1. Original unverändert sichern. Quelle und beabsichtigte Korrekturen dokumentieren. Bei LilyPond Original direkt kompilieren, Taktlängen und klingende Ereignisse unabhängig vergleichen, erst danach eine geprüfte MusicXML-Referenz erzeugen. Eine aus demselben fehlerhaften Konverter stammende Referenz ist kein unabhängiger Nachweis.
2. Native MuseScore 4.7.6 Laufzeit prüfen; sonst offizielles AppImage laden/extrahieren und mit MU_QT_QPA_PLATFORM=offscreen und QT_QPA_PLATFORM=offscreen ausführen. Kein Ausweichen auf bloße ZIP/XML-Prüfung.
3. In geschützter Arbeitsumgebung: python3 score-gate/gate.py validate /pfad/AppRun referenz.musicxml kandidat.mscz neuer-ausgabeordner
4. Bericht, native MSCZ, MusicXML-Rückexport, PDF und alle Seitenbilder prüfen. Die Software liefert absichtlich maximal TECHNICAL_PASS_VISUAL_PENDING. Alle Seiten tatsächlich betrachten; Dynamik, Pedal, Artikulation, Bögen, Stimmen, Kollisionen, Titel und Umbrüche mit der Quelle vergleichen. Musikalische Integrität zusätzlich unabhängig belegen. Bei Änderung erneut prüfen. Erst dann FREIGEGEBEN mit Bericht, Dateihash und konkretem Sichtprüfungsnachweis.
5. Ohne Nachweis keine fertige MSCZ behaupten oder als solche ausliefern. Status BLOCKIERT bzw. VORLÄUFIG mit konkreter Ursache und nächstem Weg. Kein erneutes Erfragen bereits bekannter Arbeitsanweisungen.

## Datenschutz und Grenzen
Dieses Repository ist öffentlich. Niemals unveröffentlichte Partituren oder daraus abgeleitete Dateien, Base64-Daten, PDFs oder Bilder hier einchecken oder als öffentliche Actions-Artefakte bereitstellen. CI verwendet ausschließlich synthetische Testdaten. Für konkrete Werke geschützte Umgebung oder ausdrücklich autorisierten privaten Übertragungsweg wählen. Der Workflow ist ein Pilot, keine globale technische Sperre für beliebige Chatantworten.
Die Signatur prüft Taktumfang, Tonhöhe, Einsatz, Dauer, Notensystem, Haltebögen; keine vollständige Stimmenidentität, Ausdruckssemantik, MIDI-Wiedergabe oder Seitenqualität. Nicht unterstützte Fälle (z.B. Vorschläge, transponierende Instrumente) scheitern bewusst und benötigen einen unabhängigen nativen Prüfpfad. Komplexe Stimmenführung und Ausdruck zusätzlich manuell prüfen. Kein automatischer Freigabestatus ohne Sichtprüfung.
