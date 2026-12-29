# Cassette v2 · ein Teil, oben beladbar (Design-Doc)

Stand: 2026-12-25, abgenommen im Chat (Approach + Design). Ersetzt den verklebten
Fulz/Nut-Anschluss aus [ADR 0023](../../../adr/0023-sundae-cassette-joint.md);
entsprechendes ADR 0027 wird mitgeliefert. Basis: `cad-concept-b` @ 1acab11.

## Warum

Die erste Cassette-Generation hat drei Schwächen aus dem Betrieb: Der Ausdruck
wandert durch einen seitlichen Einschub (vier Bauteile: Korpus, Frame, Wiper,
Pusher), der Anschluss ist verklebt (Eltern können den Ausdruck nie wechseln),
und das Pane ist eine separate Quelle. Die Familie will den Ausdruck wie bei
einem Bilderrahmen von oben legen, Folie darüberklemmen, und das Teil ohne
Kleben in einem Druck erhalten.

## Ziele / Nicht-Ziele

- **Ziel:** Ein gedrucktes Teil; Ausdruck + transparente Folie (gleicher Größe)
  von oben einlegbar und von sechs Nasen geklemmt; NFC-Tag eingeschlossen wie
  bisher; zweites Farbvolumen als Varianten-Parameter.
- **Nicht-Ziel:** Kein Pane-Druck mehr, keine TPU-Leiste, kein Pusher.
- **Nicht-Ziel (Anti-Ziel):** Nichts, was ein Kind öffnen, heraushebeln oder
  herausziehen kann (Tag, Folie, Nasen). Kleinteile-Zylinder-Regel bleibt.

## Constraints

- 0,4 mm Düse, 0,2 mm Schichten; PETG; INDX-Werkzeuge wie bisher (Farben über
  `PRINTS`/Varianten-Mechanismus, zweites Volumen wie bei `play_pause`).
- Brief: Tag bleibt eingeschlossen; Tag nah und parallel zum Reader; kindgerechte
  Handhabe; Positive Rastung beim Einsetzen (Surround-Cams bleiben).
- Druckbarkeit ohne Support: Nasen und Zylinder-Decke als 45°- bzw. Brücken-
  Überhang (vom Nutzer für den Drucker bestätigt).

## Ansätze (gewählt und verworfen)

1. **Tag-Ort:** Zylinder nahe Boden wie heute (gewählt) — vs. Tag auf dem
   Ausdruck oben (verworfen: ~15–17 mm PETG zur Spule, unzuverlässiger Empfang;
   Nutzerentscheid) — vs. versiegelter Innenhohlraum (verworfen: offene
   Zugänglichkeit riskiert, Nutzerentscheid: „sonst könnte das Kind den Tag
   entfernen").
2. **Komponenten:** Ein Teil, aufrecht gedruckt (gewählt) — vs. verklebtes
   Fulz/Nut (ADR 0023, verworfen: Eltern können nie wechseln) — vs. abnehmbarer
   Bezel (im Chat erwogen, Nutzer entschied: „aus 2 Teilen mach eins").
3. **Klemmung:** Schnapp-Rim (gewählt, Nutzer: „machen wir A)") — vs.
   Federarme (verworfen: zerbrechlich im Gegenseitigen Druck).
4. **Orientierung:** Aufrecht (gewählt) — die Cassette-Decke landet als erste
   Schicht auf dem Bett; Zylinder-Decke brückt in 2–3 mm Höhe (runder Überhang,
   vom Nutzer bestätigt).

## Entscheidungen

- **Ein Teil:** Korpus + Frame verschmolzen; Fulz/Nut, Wiper, Pusher,
  Pane-Ledge entfallen. `flipped=False`.
- **Tag:** Zylinder-Body startet 1–2 mm über dem Boden (Skin darunter);
  Pause wandert von 10 mm auf „knapp über dem Skin" (≈ Skin+0.05), Sticker
  liegt auf dem Skin und wird von den Folgeschichten eingeschlossen.
- **Vertiefung:** ≈ 94 × 42 mm (wie das heutige Fenster), Tiefe ≈ 1 mm für
  Karte + Folie; Folie und Ausdruck als Consumables referenziert (wie
  `paper_label`/`clear_lens`), nicht gedruckt.
- **Schnapp-Rim:** Obere Öffnung kleiner als die Vertiefung; 6 Nasen (3 je
  Längsseite), 1–2 mm in den Ausschnitt ragend, 45°-Flächen beidseitig;
  kleine Nagel-Reliefs an den Nasen für den Eltern-Wechsel.
- **Zweites Volumen:** nur die 6 Nasen; Farbe offen, Build exportiert Varianten
  (Default-Set Jet Black / Signal White / Mango Yellow, erweiterbar).
- **Unverändert:** Schuh, seitliche Rasternuten, Head-Block-Optik, Boden-
  Überstände, Surround/Guides.

## Offen für den Builder

- Exact Pause-Höhe und Brücken-Verhalten im Slicer verifizieren (Repo-Konvention:
  Pause 0.05 mm über der letzten offenen Schicht; 3MF als PrusaSlicer-Projekt
  markieren).
- Spiel für Stapel-Einbau (Karte+Folie) und Nasen-Eingriffstoleranzen auf der
  Werkbank justieren (CAD-Fixchecks als Schranken, nicht als Wahrheit).
- ADR 0027: superseded 0023; Alternativen aus 0023 übernehmen, wo sie noch
  gültig sind (Pane-Kleben, seitlicher Einschub).
