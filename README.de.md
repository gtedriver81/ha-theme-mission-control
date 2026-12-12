# Mission Control – dunkles Weltraum-Theme für Home Assistant

[English](README.md)

Die Erde bei Nacht auf Schwarz, Karten aus Graphit-Glas, Akzente in Indigo und dem Orange der Stadtlichter, und überall eine Schrift (Barlow).

![Vorschau](docs/preview.png)

*Die Vorschau ist ein HTML-Entwurf (`docs/preview.html`) mit Farben, Schrift und Hintergrund des Themes, kein Screenshot eines echten Dashboards.*

## Inhalt

| Pfad | Inhalt |
|---|---|
| `themes/mission-control.yaml` | das Theme |
| `www/background.jpg` | Hintergrund, erstellt aus NASAs "Black Marble – Americas" |
| `www/mission-control.css` | lädt die Schrift Barlow |
| `www/fonts/` | Barlow (400/500/600) und ihre Lizenz |
| `prepare_background.py` | erzeugt den Hintergrund aus dem NASA-Original neu |

## Voraussetzung

- [card-mod](https://github.com/thomasloven/lovelace-card-mod) für die Milchglas-Unschärfe der Karten. Ohne card-mod sind die Karten nur halbtransparent.

## Installation

1. **Theme:** `themes/mission-control.yaml` nach `/config/themes/mission-control/` kopieren. Alternativ das Repository in HACS als benutzerdefiniertes Repository vom Typ *Theme* hinzufügen. In der `configuration.yaml` muss stehen:
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
2. **Hintergrund und Schrift:** den Inhalt von `www/` nach `/config/www/mission-control/` kopieren. Das übernimmt HACS bei Themes nicht.
3. **Schrift-Ressource:** unter *Einstellungen → Dashboards → ⋮ → Ressourcen* `/local/mission-control/mission-control.css` als *Stylesheet* eintragen.
4. Themes neu laden: *Entwicklerwerkzeuge → YAML → Themes* oder `frontend.reload_themes`.
5. Im Profil **Mission Control** wählen und die Seite ohne Cache neu laden (Strg + Umschalt + R).

## Hinweise

- Die Schrift wird als Dashboard-Ressource geladen, und HA lädt solche Ressourcen nur auf Dashboards. Öffnest du zuerst eine Einstellungsseite, siehst du dort die Standardschrift, bis einmal ein Dashboard geöffnet war.
- Hat eine Ansicht im Dashboard-Editor einen eigenen Hintergrund, hat dieser Vorrang vor dem Theme.
- Farben: Hauptfarbe `#6C7BFF` (Indigo), Akzent `#FFA552` (Orange), Text `#F2F3F7` / `#8B8FA3`, Karten `rgba(26, 27, 34, 0.72)`.

## Quellen und Lizenzen

- Theme-Dateien: MIT, siehe [LICENSE](LICENSE).
- Hintergrund: erstellt aus [Black Marble – Americas](https://images.nasa.gov/details/GSFC_20171208_Archive_e001587), NASA Earth Observatory / Suomi NPP (2012). NASA-Bilder sind gemeinfrei. Die NASA unterstützt dieses Projekt nicht.
- Schrift: [Barlow](https://github.com/jpt/barlow) von Jeremy Tribby, SIL Open Font License 1.1 ([www/fonts/OFL.txt](www/fonts/OFL.txt)).
