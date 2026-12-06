"""One-time job: download hotlinked Unsplash/Pexels media into assets/ and
rewrite the HTML to local paths. Runs in GitHub Actions, then removes itself."""
import glob, html, os, re, subprocess, sys, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (selfhost media job)", "Accept": "image/jpeg,image/*;q=0.8,*/*;q=0.5"}
os.makedirs("assets/img", exist_ok=True)
os.makedirs("assets/video", exist_ok=True)


def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r, open(dest + ".part", "wb") as f:
                while True:
                    chunk = r.read(1 << 20)
                    if not chunk:
                        break
                    f.write(chunk)
            os.replace(dest + ".part", dest)
            print("ok", os.path.getsize(dest), dest, flush=True)
            return
        except Exception as e:  # noqa: BLE001
            print("retry", attempt, url, e, flush=True)
    sys.exit("failed: " + url)


pages = sorted(glob.glob("*.html"))
UNSPLASH = re.compile(r'https://images\.unsplash\.com/(photo-[0-9a-z-]+)\?([^"\'\s)]*)')
POSTER = re.compile(r'https://images\.pexels\.com/videos/20212126/[^"\'\s)]*')
VIDEO = re.compile(r'https://videos\.pexels\.com/video-files/20212126/[^"\'\s)]*')

mapping = {}
for p in pages:
    src = open(p, encoding="utf-8").read()
    for m in UNSPLASH.finditer(src):
        raw = m.group(0)
        q = dict(kv.split("=", 1) for kv in html.unescape(m.group(2)).split("&") if "=" in kv)
        w = q.get("w", "1600")
        q.update({"fm": "jpg", "q": "82"})
        q.pop("auto", None)
        url = "https://images.unsplash.com/%s?%s" % (m.group(1), "&".join("%s=%s" % kv for kv in q.items()))
        name = "assets/img/%s-w%s.jpg" % (m.group(1).replace("photo-", ""), w)
        mapping[raw] = (url, name)
    for m in POSTER.finditer(src):
        mapping[m.group(0)] = (
            "https://images.pexels.com/videos/20212126/aerial-arrangement-banquet-blue-20212126.jpeg?fm=jpg&w=2560&cs=tinysrgb",
            "assets/img/hero-video-poster.jpg")
    for m in VIDEO.finditer(src):
        mapping[m.group(0)] = (html.unescape(m.group(0)), "assets/video/hero-vineyard-2560.mp4")

print(len(mapping), "unique media URLs", flush=True)
for raw, (url, name) in mapping.items():
    fetch(url, name)

vid = "assets/video/hero-vineyard-2560.mp4"
if os.path.exists(vid):
    size = os.path.getsize(vid)
    print("video bytes", size, flush=True)
    if size > 50 * 1024 * 1024:
        tmp = vid + ".tmp.mp4"
        subprocess.run(["ffmpeg", "-y", "-i", vid, "-c:v", "libx264", "-preset", "slow", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", tmp], check=True)
        os.replace(tmp, vid)
    else:
        tmp = vid + ".tmp.mp4"
        subprocess.run(["ffmpeg", "-y", "-i", vid, "-c", "copy", "-an", "-movflags", "+faststart", tmp], check=True)
        os.replace(tmp, vid)
    print("video final bytes", os.path.getsize(vid), flush=True)
    if os.path.getsize(vid) > 95 * 1024 * 1024:
        sys.exit("video too large")

for p in pages:
    src = open(p, encoding="utf-8").read()
    for raw in sorted(mapping, key=len, reverse=True):
        src = src.replace(raw, mapping[raw][1])
    open(p, "w", encoding="utf-8").write(src)

left = []
for p in pages + glob.glob("css/*.css"):
    left += [(p, u) for u in re.findall(r'https://(?:images\.unsplash|images\.pexels|videos\.pexels)[^"\'\s)]*', open(p).read())]
if left:
    sys.exit("external media left: %r" % left[:5])
total = sum(os.path.getsize(f) for f in glob.glob("assets/img/*") + glob.glob("assets/video/*"))
print("TOTAL media bytes", total, flush=True)
