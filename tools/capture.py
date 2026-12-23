"""Turn testnet pools of the #1766 shape into corpus entries: the real CHANGE_TRUST envelope the network accepted."""
import json,ssl,urllib.request,pathlib,sys,concurrent.futures as cf
P=pathlib.Path(__file__).parent; ctx=ssl.create_default_context(cafile='/etc/ssl/cert.pem'); H='https://horizon-testnet.stellar.org'
get=lambda u:json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),context=ctx,timeout=15))
def one(h):
    ops=get(f"{H}/liquidity_pools/{h['pool']}/operations?limit=20&order=asc")['_embedded']['records']
    o=next((o for o in ops if o['type']=='change_trust' and o['transaction_successful']),None)
    if not o: return None
    t=get(f"{H}/transactions/{o['transaction_hash']}")
    return {'id':'cap38-pool-trustline-issuer-order-'+h['pool'][:8],'cap':38,'protocol_version':get(f"{H}/ledgers/{t['ledger']}")['protocol_version'],
      'source':{'network':'testnet','tx':t['hash'],'ledger':t['ledger'],'time':t['created_at']},'synthetic':False,'xdr_type':'TransactionEnvelope','xdr':t['envelope_xdr'],
      'expected':{'reserves':[r['asset'] for r in h['reserves']],'pool_id':h['pool']},'sightings':['js-stellar-sdk#1766']}
hits=json.load(open(P/'pools-testnet.json'))['hits'][:12]
with cf.ThreadPoolExecutor(4) as ex: es=[e for e in ex.map(one,hits) if e]
json.dump(es,open(P.parent/'corpus/testnet-pool-trustlines.json','w'),indent=1); print(len(es),'captured of',len(hits),[(e['source']['time'],e['protocol_version'],len(e['xdr'])) for e in es])
