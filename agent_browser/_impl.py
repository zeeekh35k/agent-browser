import sys, re, html, urllib.request
def snap(u):
    rq=urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0"})
    t=urllib.request.urlopen(rq, timeout=20).read().decode("utf-8","ignore")
    t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
    els=re.findall(r"<(a|button|input|h1|h2|h3|p)\b[^>]*>(.*?)</\1>", t, flags=re.S)
    out=[]; i=0
    for tag,txt in els[:60]:
        i+=1; clean=html.unescape(re.sub(r"<[^>]+>","",txt)).strip()[:80]
        if clean: out.append({"ref":f"e{i}","role":tag,"text":clean})
    return out
def main():
    a=sys.argv[1:]
    if not a or not a[-1].startswith("http"): print("usage: python -m agent_browser snapshot <url>"); return
    import json
    print(json.dumps({"url":a[-1],"elements":len(snap(a[-1]))}, ensure_ascii=False))
    for e in snap(a[-1])[:20]: print(f'[{e["ref"]}] {e["role"]:<8} {e["text"]}')
if __name__=="__main__": main()
