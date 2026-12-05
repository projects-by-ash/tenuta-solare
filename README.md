# Tenuta Solare — hotel website

Homepage and page stubs for **Tenuta Solare**, a fictional hotel on a sunny Italian vineyard (practice project).
Pure HTML and CSS: no JavaScript, no build step and no dependencies.

## Run it locally
Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Structure
```
index.html          Homepage (finished)
stay.html           Stub
dine.html           Stub
wine.html           Stub
experiences.html    Stub
book.html           Booking request form (demo, sends nothing)
css/style.css       All styles (palette and fonts at the top)
assets/video/       Fallback hero clip (slow pan over the hero image)
```

## Images
Photos are free stock images from Unsplash (Unsplash License), loaded from Unsplash's image CDN at web sizes
(about 2000px wide for the hero, 1200px elsewhere, compressed and served as WebP/AVIF where the browser supports it).

| Used for | Photo | Photographer |
|---|---|---|
| Hero poster, vineyard | https://unsplash.com/photos/pnigODapPek | Johny Goerend |
| House and pool | https://unsplash.com/photos/cCb5SMpxusA | Nick George |
| Steak on the grill | https://unsplash.com/photos/9Qs_9n2oSJo | Matt Connor |
| Wine cellar | https://unsplash.com/photos/nCqucqW7DAo | Jametlene Reskp |
| Suite | https://unsplash.com/photos/T5pL6ciEn-I | visualsofdana |

To swap a photo, replace its `photo-...` id in the HTML. The experience cards use inline SVG illustrations.

## Hero video
The hero plays an aerial clip of Tuscany by Attila Pergel on Pexels (free licence):
https://www.pexels.com/video/27401951/ . It loads straight from Pexels (720p on phones, 1080p on larger screens).
If that can't load, the page falls back to `assets/video/hero-fallback.mp4`, and then to the poster image.
To host the clip yourself, download it from Pexels, save it as `assets/video/hero.mp4`, and change the `src` values in `index.html`.

## How it works without JavaScript
- Mobile menu: a hidden checkbox and a label (the hamburger icon)
- Header turns solid on scroll, and sections fade in: CSS scroll-driven animations (Chrome, Edge, Safari 26+). Other browsers show everything without the effect.
- Carousels and gallery: CSS scroll-snap (swipe on phones, scroll or shift-scroll on desktop)
- FAQ: native `<details>` elements
- Forms submit to `book.html`. There is no booking system yet.

## Design
- Fonts: Cormorant Garamond (headings) and Inter (body), from Google Fonts
- Colours: cream `#f6efe3`, terracotta `#b5562f`, olive `#5e6b3a`, Chianti red `#7a1f2b`
- Motion: background video, fade-up reveals on scroll, image zoom on the feature sections. Motion is turned off for visitors who prefer reduced motion.
- Ratings, awards and reviews are sample content and are labelled as such on the page.

## Publish free with GitHub Pages
Repository → Settings → Pages → Source: "Deploy from a branch" → Branch: `main`, folder `/ (root)` → Save.
The site appears at `https://<your-username>.github.io/<repo-name>/` after a minute or two.
