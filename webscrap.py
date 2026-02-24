import os
import json
import csv
import argparse
import requests
import zipfile
import io
from pathlib import Path

OUTPUT_DIR = Path("web_output")
OUTPUT_DIR.mkdir(exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# ============================================================
# Utility
# ============================================================

def save_jsonl(records, path):
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[✓] Saved {len(records)} records → {path}")


def safe_get(url, params=None, timeout=60):
    try:
        r = requests.get(url, headers=HEADERS, params=params, timeout=timeout)
    except requests.RequestException as e:
        print(f"[!] Request error: {url}")
        print("Error:", str(e))
        return None

    if r.status_code != 200:
        print(f"[!] Request failed: {url}")
        print("Status:", r.status_code)
        print("Response preview:", r.text[:200])
        return None
    return r


def read_tsv_rows_from_zip(zf, file_name):
    with zf.open(file_name) as f:
        reader = csv.reader(io.TextIOWrapper(f, encoding="utf-8"), delimiter="\t")
        return [row for row in reader if row]


def _looks_like_single_word(text):
    cleaned = " ".join(text.strip().split())
    return " " not in cleaned


# ============================================================
# 1️⃣ DAKSHINA
# ============================================================

def fetch_dakshina(limit=None):
    print("\n[DAKSHINA] Downloading dataset...")

    url = "https://huggingface.co/datasets/suhani-sarvam/google-dakshina/resolve/main/google-dakshina.csv"
    r = safe_get(url)
    if not r:
        return

    records_sent = []
    records_lex = []

    reader = csv.DictReader(io.StringIO(r.content.decode("utf-8", errors="replace")))
    for row in reader:
        if row.get("lang_code") != "pa":
            continue
        indic = (row.get("indic") or "").strip()
        roman = (row.get("roman") or "").strip()
        if not indic or not roman:
            continue

        rec = {
            "gurmukhi": indic,
            "roman": roman
        }
        if _looks_like_single_word(indic):
            records_lex.append(rec)
        else:
            records_sent.append(rec)

    if limit is not None:
        records_sent = records_sent[:limit]
        records_lex = records_lex[:limit]

    save_jsonl(records_sent, OUTPUT_DIR / "dakshina_sentences.jsonl")
    save_jsonl(records_lex, OUTPUT_DIR / "dakshina_lexicon.jsonl")


# ============================================================
# 2️⃣ AKSHARANTAR (Raw Git LFS path)
# ============================================================

def fetch_aksharantar(limit=None):
    print("\n[AKSHARANTAR] Downloading Punjabi subset...")

    url = "https://huggingface.co/datasets/ai4bharat/aksharantar/resolve/main/pan.zip"
    r = safe_get(url)
    if not r:
        return

    records = []

    try:
        z = zipfile.ZipFile(io.BytesIO(r.content))
    except zipfile.BadZipFile:
        print("[!] Aksharantar zip is invalid")
        save_jsonl(records, OUTPUT_DIR / "aksharantar_words.jsonl")
        return

    for file_name in ["pan_train.json", "pan_test.json", "pan_valid.json"]:
        if file_name not in z.namelist():
            print(f"  Missing {file_name} in pan.zip")
            continue

        print(f"  Parsing {file_name}...")
        with z.open(file_name) as f:
            for line in io.TextIOWrapper(f, encoding="utf-8"):
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue

                native = (obj.get("native word") or obj.get("native") or "").strip()
                roman = (obj.get("english word") or obj.get("transliteration") or "").strip()
                if native and roman:
                    records.append({"gurmukhi": native, "roman": roman})

    if limit is not None:
        records = records[:limit]

    save_jsonl(records, OUTPUT_DIR / "aksharantar_words.jsonl")


# ============================================================
# 3️⃣ WIKIPEDIA (Robust)
# ============================================================

def fetch_wikipedia_sample(limit=20):
    print("\n[WIKIPEDIA] Fetching sample articles...")

    api_url = "https://pa.wikipedia.org/w/api.php"

    records = []
    target = max(1, int(limit))
    while len(records) < target:
        batch_size = min(50, target - len(records))
        params = {
            "action": "query",
            "format": "json",
            "generator": "random",
            "grnnamespace": 0,
            "grnlimit": batch_size,
            "prop": "extracts",
            "explaintext": True,
            "exchars": 2500
        }

        r = safe_get(api_url, params=params, timeout=45)
        if not r:
            break

        try:
            data = r.json()
        except Exception:
            break

        pages = data.get("query", {}).get("pages", {})
        if not pages:
            break

        for p in pages.values():
            text = (p.get("extract") or "").strip()
            title = (p.get("title") or "").strip()
            if title and text:
                records.append({"title": title, "gurmukhi_text": text})
                if len(records) >= target:
                    break

    save_jsonl(records, OUTPUT_DIR / "wikipedia_gurmukhi.jsonl")


def _count_jsonl(path):
    p = Path(path)
    if not p.exists():
        return 0
    with open(p, "r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def write_stats():
    stats = {
        "dakshina_sentences": _count_jsonl(OUTPUT_DIR / "dakshina_sentences.jsonl"),
        "dakshina_lexicon": _count_jsonl(OUTPUT_DIR / "dakshina_lexicon.jsonl"),
        "aksharantar_words": _count_jsonl(OUTPUT_DIR / "aksharantar_words.jsonl"),
        "wikipedia_gurmukhi": _count_jsonl(OUTPUT_DIR / "wikipedia_gurmukhi.jsonl")
    }
    stats["total_records"] = sum(stats.values())
    with open(OUTPUT_DIR / "stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(f"[✓] Saved stats → {OUTPUT_DIR / 'stats.json'}")


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch Punjabi transliteration datasets")
    parser.add_argument("--all", action="store_true", help="Fetch all sources (default behavior)")
    parser.add_argument("--dakshina", action="store_true", help="Fetch Dakshina only")
    parser.add_argument("--aksharantar", action="store_true", help="Fetch Aksharantar only")
    parser.add_argument("--wikipedia", action="store_true", help="Fetch Wikipedia only")
    parser.add_argument("--limit", type=int, default=None, help="Per-source max records")
    args = parser.parse_args()

    print("="*60)
    print(" GURMUKHI → ROMAN  |  Network-Safe Fetcher")
    print("="*60)

    selected = any([args.dakshina, args.aksharantar, args.wikipedia])

    if args.all or not selected:
        fetch_dakshina(limit=args.limit)
        fetch_aksharantar(limit=args.limit)
        fetch_wikipedia_sample(limit=args.limit or 20)
    else:
        if args.dakshina:
            fetch_dakshina(limit=args.limit)
        if args.aksharantar:
            fetch_aksharantar(limit=args.limit)
        if args.wikipedia:
            fetch_wikipedia_sample(limit=args.limit or 20)

    write_stats()

    print("\n[DONE]")           