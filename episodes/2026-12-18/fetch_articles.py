import re, urllib.request, html, sys

def clean(t):
    t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S|re.I)
    t = re.sub(r'<style.*?</style>', ' ', t, flags=re.S|re.I)
    ps = re.findall(r'<p[^>]*>(.*?)</p>', t, flags=re.S|re.I)
    out=[]
    for p in ps:
        p = re.sub(r'<[^>]+>', '', p)
        p = html.unescape(p).strip()
        p = re.sub(r'\s+', ' ', p)
        if len(p) > 40:
            out.append(p)
    return out

urls = {
 'nvidia_wired': 'https://www.wired.com/story/howard-lutnick-tells-senators-the-nvidia-scandal-is-everyones-fault-but-his-own/',
 'nvidia_tc1': 'https://techcrunch.com/2026/12/17/lutnick-stands-by-embattled-nvidia-ceo-jensen-huang/',
 'nvidia_tc2': 'https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/',
 'nvidia_tc3': 'https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/',
 'jurilo': 'https://www.ithome.com/1/044/311.htm',
 'grok': 'https://techcrunch.com/2026/12/17/grok-offered-suicide-advice-to-a-man-who-gambled-away-his-savings-lawsuit-says/',
 'duolingo': 'https://www.wired.com/story/duolingo-went-ai-first-some-power-users-are-rage-quitting/',
 'qualcomm': 'https://www.ithome.com/1/044/262.htm',
}

for k,u in urls.items():
    print('\n===== %s =====' % k)
    try:
        req = urllib.request.Request(u, headers={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'})
        body = urllib.request.urlopen(req, timeout=25).read().decode('utf-8','ignore')
        ps = clean(body)
        for p in ps[:10]:
            print('-', p)
    except Exception as e:
        print('ERR', e)