"""Pools whose two assets share a code: how often does G... text order differ from key-byte order? usage: pools.py testnet|mainnet SECONDS"""
import json,ssl,sys,urllib.request,base64,time,random
ctx=ssl.create_default_context(cafile='/etc/ssl/cert.pem')
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),context=ctx,timeout=15))
raw=lambda g:base64.b32decode(g)[1:33]
differs=lambda x,y:(x<y)!=(raw(x)<raw(y))
rng=random.Random(1); key=lambda:base64.b32encode(bytes([48])+rng.randbytes(32)+b'\0\0').decode()
ctl=sum(differs(key(),key()) for _ in range(20000))/20000
host={'testnet':'horizon-testnet','mainnet':'horizon'}[sys.argv[1]]
u=f'https://{host}.stellar.org/liquidity_pools?limit=200&order=desc'; n=0;same=0;issuers=set();hit=[];t=time.time();done=False
while time.time()-t<float(sys.argv[2]):
    try: d=get(u)
    except OSError: time.sleep(1);continue
    r=d['_embedded']['records']
    if not r: done=True;break
    for p in r:
        n+=1;a=[x['asset'].split(':') for x in p['reserves']]
        if len(a[0])==2 and len(a[1])==2 and a[0][0]==a[1][0]:
            same+=1; issuers.add((a[0][1],a[1][1]))
            if differs(a[0][1],a[1][1]): hit.append({'pool':p['id'],'reserves':p['reserves'],'trustlines':p['total_trustlines']})
    u=d['_links']['next']['href']
print(json.dumps({'network':sys.argv[1],'read_all':done,'pools_read':n,'same_code':same,'distinct_issuer_pairs':len(issuers),'random_key_control_differs':ctl,'order_differs':len(hit),'hits':hit[:20]},indent=1))
