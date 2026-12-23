// Replays three corpus entries through one installed @stellar/stellar-sdk. usage: node sightings.cjs <dir with node_modules>
const path=require('path'),S=require(path.resolve(process.argv[2],'node_modules/@stellar/stellar-sdk'));
const {Asset,StrKey,LiquidityPoolAsset,getLiquidityPoolId,xdr,scValToNative,Operation,MuxedAccount,Account}=S;
const out={}; const t=(k,f)=>{try{out[k]=f()}catch(e){out[k]='THROWS '+String(e.message).slice(0,110)}};
// entry 1 (#1766): issuer bytes 0x00.. < 0xff.., found so that strkey text order is reversed
const k=(a)=>StrKey.encodeEd25519PublicKey(Buffer.from([a,...Array(31).fill(7)]));
let lo,hi; for(let i=0;i<256&&!lo;i++)for(let j=i+1;j<256;j++){if(k(i)>k(j)){lo=k(i);hi=k(j);break}}
const A=new Asset('USD',lo),B=new Asset('USD',hi);
out.issuers=[lo,hi];
t('1766 compare(low key, high key), network says -1',()=>Asset.compare(A,B));
t('1766 pool asset in network order',()=>{new LiquidityPoolAsset(A,B,30);return 'accepted'});
t('1766 pool id in network order',()=>Buffer.from(getLiquidityPoolId('constant_product',{assetA:A,assetB:B,fee:30})).toString("hex"));
// entry 2 (#1789)
const m=xdr.ScVal.scvMap([new xdr.ScMapEntry({key:xdr.ScVal.scvU32(1),val:xdr.ScVal.scvU32(10)}),new xdr.ScMapEntry({key:xdr.ScVal.scvSymbol('1'),val:xdr.ScVal.scvU32(20)})]);
out['1789 map xdr']=m.toXDR('base64');
t('1789 entries kept of 2',()=>{const v=scValToNative(m);return v instanceof Map?v.size:Array.isArray(v)?v.length:Object.keys(v).length});
// entry 3 (#1785)
t('1785 id "0x10": id() vs id in the M-address',()=>{const a=new MuxedAccount(new Account(lo,'1'),'0x10');return a.id()+' vs '+Buffer.from(StrKey.decodeMed25519PublicKey(a.accountId())).readBigUInt64BE(32)});
console.log(JSON.stringify(out,null,1));
