// Replays captured testnet envelopes. usage: node replay.cjs <dir with node_modules>. Checks: decodes, pool id matches the network, re-encodes to the same bytes.
const path=require('path'),fs=require('fs'),S=require(path.resolve(process.argv[2],'node_modules/@stellar/stellar-sdk'));
const n={pass:0,mishandled:0},why={};
for(const e of JSON.parse(fs.readFileSync(path.join(__dirname,'corpus/testnet-pool-trustlines.json')))){
  let r;try{const tx=S.TransactionBuilder.fromXDR(e.xdr,S.Networks.TESTNET);
    const lines=(tx.innerTransaction||tx).operations.filter(o=>o.type==='changeTrust'&&o.line.getLiquidityPoolParameters).map(o=>Buffer.from(S.getLiquidityPoolId('constant_product',o.line.getLiquidityPoolParameters())).toString('hex'));
    r=!lines.includes(e.expected.pool_id)?'pool id differs':S.xdr.TransactionEnvelope.fromXDR(e.xdr,'base64').toXDR('base64')!==e.xdr?'bytes differ':null}catch(x){r='threw: '+x.message}
  if(r){n.mishandled++;why[r]=(why[r]||0)+1}else n.pass++}
console.log(path.basename(process.argv[2]),JSON.stringify({...n,why}));
