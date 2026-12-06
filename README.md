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
stay.html           Built
dine.html           Built
wine.html           Built
experiences.html    Built
book.html           Booking request form (demo, sends nothing)
css/style.css       All styles (palette and fonts at the top)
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
| Harvest (experience card, gallery) | https://unsplash.com/photos/iZZe5KBaCNk | Annie Lang |
| Terrace tasting | https://unsplash.com/photos/3etN9PY6iNw | photo nic |
| Fire and steak class | https://unsplash.com/photos/Skwwks66sf0 | Hermes Rivera |
| Vineyard walk | https://unsplash.com/photos/5f23KdhZUtQ | Elodie Debard |
| Sunset from the ridge (gallery) | https://unsplash.com/photos/r9RW20TrQ0Y | Luca Micheli |
| Five wines on the terrace (gallery) | https://unsplash.com/photos/ShQzSZzD0CA | Timur Kozmenko |
| A day: harvest at dawn | https://unsplash.com/photos/ApoYbda6_3Y | Thomas Schaefer |
| A day: lunch under the pergola | https://unsplash.com/photos/0nLUljZ1cls | Paulina S. |
| A day: cellar tour | https://unsplash.com/photos/ymeKNdGU3R0 | Liv Kao |
| A day: sunset terrace | https://unsplash.com/photos/0Nbbp8TfDBc | Mattia Poli |
| Private winemaker dinner | https://unsplash.com/photos/2NanN16SP7s | Fantesca Estate & Winery |
| Proposal on the ridge | https://unsplash.com/photos/O1fZYFpXvFQ | Ani Kolleshi |
| Group and company days | https://unsplash.com/photos/nnQO__uWMrE | Birk Enwald |
| Wine: hero, villa among the vines | https://unsplash.com/photos/h2m-eLgr6i8 | Rafael Peier |
| Wine: our story, barrel cellar | https://unsplash.com/photos/NUD6cWNdBv8 | Daniel Vogel |
| Wine: terroir, misty vineyard | https://unsplash.com/photos/vDz61AKzSU0 | Lx1 |
| Wine: Solare Rosso Riserva | https://unsplash.com/photos/o6qJsBV5m-I | Moses Sichach |
| Wine: Collina Bianco | https://unsplash.com/photos/mS18eBbUyrI | Puscas Adryan |
| Wine: Vin Santo del Sole | https://unsplash.com/photos/L7VB4rOwcRQ | Kateryna T |
| Wine: the winemaker | https://unsplash.com/photos/8Ivc2OSs_Ng | Timothé Durand |
| Wine: cellar shop and club | https://unsplash.com/photos/8Q242-OzA7k | Federica Abbinante |
| Stay: hero, doors onto the hills | https://unsplash.com/photos/aPlq_OV6DaQ | Caroline Badran |
| Stay: suite with fireplace | https://unsplash.com/photos/W3bI-XFSu5A | Clay Banks |
| Stay: suite seating corner | https://unsplash.com/photos/UrvtBb0-YEw | Clay Banks |
| Stay: suite bathroom | https://unsplash.com/photos/N28_W8cQn5M | Dan Smedley |
| Stay: suite window view | https://unsplash.com/photos/BK7d-XuN2co | Alessandro Guarino |
| Stay: suite dresser | https://unsplash.com/photos/Bpaie4LlJSY | Clay Banks |
| Stay: cottage among the vines | https://unsplash.com/photos/RSb_8pXKW00 | Ositadinma Onyeobi |
| Stay: cottage bedroom | https://unsplash.com/photos/fS-glN1EdSY | Grant Durr |
| Stay: cottage sunset window | https://unsplash.com/photos/pbXEoseiUOc | Casper Westera |
| Stay: cottage bathroom | https://unsplash.com/photos/58qHGTnnUIo | Poojan Thanekar |
| Stay: cottage terrace | https://unsplash.com/photos/z3lhOMyuwsA | Seth Vega |
| Stay: cottage patio | https://unsplash.com/photos/JBbUJpq2WF8 | Jonah Townsley |
| Dine: hero, candlelit table at sunset | https://unsplash.com/photos/NvGyjAwG1Gg | Tomi Saputra |
| Dine: chef plating steak | https://unsplash.com/photos/MaWMfm-HCqQ | Urban Gyllström |
| Dine: fresh pasta by hand | https://unsplash.com/photos/4nXkhLCrkLo | Jorge Zapata |
| Dine: estate olive oil | https://unsplash.com/photos/M88V7K64hTA | Ahmet Koç |
| Book: hero, autumn vineyards | https://unsplash.com/photos/7Zx1UNYjG04 | Jonah Townsley |
| A day: dinner at La Brace | https://unsplash.com/photos/UEjjO-aJtZ8 | Romain Gal |

To swap a photo, replace its `photo-...` id in the HTML. The badges and icons are inline SVG drawings on purpose.

## Hero video
The hero plays a drone shot of an evening dinner under string lights in the Italian countryside, by Marian Croitoru on Pexels
(free licence): https://www.pexels.com/video/20212126/ . It loads straight from Pexels at 2560×1440. The poster is the clip's own
Pexels preview frame, which shows until the video starts.

## How it works without JavaScript
- Mobile menu: a hidden checkbox and a label (the hamburger icon)
- Header turns solid on scroll, and sections fade in: CSS scroll-driven animations (Chrome, Edge, Safari 26+). Other browsers show everything without the effect.
- Carousels and gallery: CSS scroll-snap (swipe on phones, scroll or shift-scroll on desktop)
- FAQ: native `<details>` elements
- Forms submit to `book.html`. There is no booking system yet.

## Design
- Fonts: Cormorant Garamond (headings) and Inter (body), from Google Fonts
- Colours: cream `#f6efe3`, beige `#efe4d2`, olive `#5e6b3a`, dark brown `#2a211c`, orange buttons `#9d4722`, terracotta accents `#b5562f`
- Motion: background video, fade-up reveals on scroll, image zoom on the feature sections. Motion is turned off for visitors who prefer reduced motion.
- Ratings, awards and reviews are sample content and are labelled as such on the page.

## Publish free with GitHub Pages
Repository → Settings → Pages → Source: "Deploy from a branch" → Branch: `main`, folder `/ (root)` → Save.
The site appears at `https://<your-username>.github.io/<repo-name>/` after a minute or two.
