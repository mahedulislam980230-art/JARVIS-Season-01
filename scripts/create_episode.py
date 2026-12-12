import os, json, re, sys
import requests, feedparser

KEY = os.environ.get("GROQ_API_KEY")
MODEL = os.environ.get("LLM_MODEL", "llama-3.3-70b-versatile")
if not KEY:
    raise SystemExit("Missing GROQ_API_KEY. Add it in GitHub Actions Secrets.")

FEEDS = [
    "https://www.nasa.gov/feed/",
    "https://www.sciencedaily.com/rss/top/science.xml",
    "https://www.sciencedaily.com/rss/top/technology.xml"
]
items = []
for url in FEEDS:
    try:
        feed = feedparser.parse(url)
        for e in feed.entries[:8]:
            link = e.get("link", "")
            title = e.get("title", "").strip()
            summary = re.sub("<[^>]+>", " ", e.get("summary", ""))[:900]
            if title and link.startswith("http"):
                items.append({"title": title, "url": link, "summary": summary})
    except Exception as ex:
        print("Feed warning:", url, ex)

if not items:
    items = [
        {"title":"NASA science discoveries and Earth science", "url":"https://science.nasa.gov/","summary":"NASA science portal. Use only claims verifiable from this source."},
        {"title":"ScienceDaily science news", "url":"https://www.sciencedaily.com/","summary":"Science news portal. Use only claims verifiable from this source."}
    ]

prompt = {
 "task":"Create an original 35-50 second vertical short for a general audience.",
 "rules":[
  "Use only facts clearly supported by the supplied source titles/summaries. If a detail is uncertain, omit it.",
  "Do not copy headlines or scripts. Explain in fresh wording.",
  "Create exactly 5 scenes. Each scene has concise Bangla and natural English narration.",
  "Keep the two language lines meaning-equivalent, not literal awkward translations.",
  "No medical, financial, political persuasion, dangerous challenge, or sensational false claim.",
  "Each scene must cite one exact URL from the supplied sources list.",
  "Return JSON only, no markdown."
 ],
 "schema":{"title":"string","description":"string","scenes":[
  {"title_bn":"string","title_en":"string","line_bn":"string","line_en":"string","source_url":"one supplied URL"}
 ]},
 "sources":items[:20]
}
resp = requests.post(
 "https://api.groq.com/openai/v1/chat/completions",
 headers={"Authorization":f"Bearer {KEY}","Content-Type":"application/json"},
 json={"model":MODEL,"temperature":0.35,"messages":[
  {"role":"system","content":"You are a cautious bilingual science explainer and fact-checking editor."},
  {"role":"user","content":json.dumps(prompt,ensure_ascii=False)}
 ]}, timeout=90)
resp.raise_for_status()
content = resp.json()["choices"][0]["message"]["content"]
content = re.sub(r"^```(?:json)?|```$", "", content.strip(), flags=re.M).strip()
data = json.loads(content)
allowed = {x["url"] for x in items}
scenes = data.get("scenes", [])
if len(scenes) != 5:
    raise SystemExit("Episode must contain exactly 5 scenes.")
for s in scenes:
    if s.get("source_url") not in allowed:
        raise SystemExit("Rejected: scene contains a source URL not present in collected feeds.")
    for k in ("title_bn","title_en","line_bn","line_en"):
        if not s.get(k) or len(s[k]) > 350:
            raise SystemExit("Rejected: missing or overlong scene field: "+k)
data["scenes"] = scenes
data["sources"] = sorted({s["source_url"] for s in scenes})
os.makedirs("public", exist_ok=True)
with open("public/episode.json","w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=2)
print("Created bilingual episode:", data["title"])
