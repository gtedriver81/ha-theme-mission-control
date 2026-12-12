# Mission Control – a dark space theme for Home Assistant

[Deutsch](README.de.md)

Night-side Earth on black, graphite glass cards, indigo and city-light orange accents, and one font (Barlow) everywhere.

![Preview](docs/preview.png)

*The preview is an HTML mockup (`docs/preview.html`) with the theme's colours, font and background, not a screenshot of a real dashboard.*

## What's inside

| Path | Content |
|---|---|
| `themes/mission-control.yaml` | the theme |
| `www/background.jpg` | background, built from NASA's "Black Marble – Americas" |
| `www/mission-control.css` | loads the Barlow font |
| `www/fonts/` | Barlow (400/500/600) and its licence |
| `prepare_background.py` | rebuilds the background from the NASA original |

## Requirements

- [card-mod](https://github.com/thomasloven/lovelace-card-mod) for the frosted glass blur on cards. Without it, cards are just translucent.

## Installation

1. **Theme:** copy `themes/mission-control.yaml` to `/config/themes/mission-control/`. Or add this repository to HACS as a custom repository (type *Theme*). Your `configuration.yaml` needs:
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
2. **Background and font:** copy the contents of `www/` to `/config/www/mission-control/`. HACS does not do this for themes.
3. **Font resource:** go to *Settings → Dashboards → ⋮ → Resources* and add `/local/mission-control/mission-control.css` with type *Stylesheet*.
4. Reload themes: *Developer tools → YAML → Themes*, or `frontend.reload_themes`.
5. Pick **Mission Control** in your profile, then hard-refresh the browser (Ctrl+Shift+R).

## Notes

- The font stylesheet is a dashboard resource, so Home Assistant only loads it on dashboards. If you open a settings page first, it shows the default font until a dashboard has been opened once.
- A view with its own background set in the dashboard editor overrides the theme background.
- Colours: primary `#6C7BFF` (indigo), accent `#FFA552` (orange), text `#F2F3F7` / `#8B8FA3`, cards `rgba(26, 27, 34, 0.72)`.

## Credits and licences

- Theme files: MIT, see [LICENSE](LICENSE).
- Background: built from [Black Marble – Americas](https://images.nasa.gov/details/GSFC_20171208_Archive_e001587), NASA Earth Observatory / Suomi NPP (2012). NASA imagery is public domain. NASA does not endorse this project.
- Font: [Barlow](https://github.com/jpt/barlow) by Jeremy Tribby, SIL Open Font License 1.1 ([www/fonts/OFL.txt](www/fonts/OFL.txt)).
