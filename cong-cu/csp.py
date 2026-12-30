# tinh lai lop chan ma la (CSP): chi chay dung cac doan script co san trong trang. CHAY LAI moi khi sua script: python3 csp.py <thu muc web>
import re,hashlib,base64,sys,os
W=sys.argv[1]
for f in ("thethao/index.html","thucung/index.html","de/index.html"):
    p=os.path.join(W,f); s=open(p,encoding='utf-8',newline='').read(); s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?','',s)
    h=" ".join("'sha256-"+base64.b64encode(hashlib.sha256(x.replace('\r\n','\n').encode()).digest()).decode()+"'" for x in re.findall(r'<script>(.*?)</script>',s,re.S))
    c=f"default-src 'none'; script-src {h}; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' data: https://fonts.gstatic.com; img-src 'self' data: blob: https:; media-src 'self' data: blob:; connect-src 'self' https://ingiday-anh.ingiday-anh.workers.dev; base-uri 'none'; form-action 'none'; object-src 'none'"
    m=re.search(r'<meta charset="?utf-8"?>\n?',s,re.I); s=s[:m.end()]+f'<meta http-equiv="Content-Security-Policy" content="{c}">\n'+s[m.end():]
    open(p,'w',encoding='utf-8',newline='').write(s); print(f,len(re.findall(r'<script>',s)),'script')
