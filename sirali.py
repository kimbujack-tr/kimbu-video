"""videolar/ klasorunden sirada olan, daha once paylasilmamis videoyu secer."""
import os
from pathlib import Path

VARSAYILAN = "Her gun yeni bir hikaye. Takip etmeyi unutma!"

klasor = Path("videolar")
atilan_dosya = Path("atilanlar.txt")
atilanlar = set(atilan_dosya.read_text(encoding="utf-8").split()) if atilan_dosya.exists() else set()
videolar = sorted(p.name for p in klasor.glob("*.mp4"))
siradaki = [v for v in videolar if v not in atilanlar]

cikis = os.environ.get("GITHUB_OUTPUT")


def yaz(satir):
    print(satir)
    if cikis:
        with open(cikis, "a", encoding="utf-8") as f:
            f.write(satir + "\n")


if not siradaki:
    print("Paylasilacak yeni video kalmadi. videolar/ klasorune yeni video ekle.")
    yaz("var=0")
else:
    ad = siradaki[0]
    yazi = klasor / (Path(ad).stem + ".txt")
    aciklama = yazi.read_text(encoding="utf-8").strip() if yazi.exists() else VARSAYILAN
    Path("cikti").mkdir(exist_ok=True)
    Path("cikti/aciklama.txt").write_text(aciklama, encoding="utf-8")
    yaz("var=1")
    yaz(f"video={ad}")
    print(f"Kalan video: {len(siradaki)}")
