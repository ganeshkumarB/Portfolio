// (texels hidden inside other clay come out black: they count as gaps too)
// fills the unused gaps of each baked picture with nearby colour, so small sizes show no dark seams
const sh=require(require('os').homedir()+'/Documents/GitHub/prompt-gallery/node_modules/sharp'),[,,dir,...ids]=process.argv;
(async()=>{for(const id of ids){const {data,info}=await sh(`${dir}/w${id}.png`).removeAlpha().raw().toBuffer({resolveWithObject:true});let n=info.width;const L=[];let a=new Float32Array(n*n*4);
for(let i=0;i<n*n;i++){const r=data[i*3],g=data[i*3+1],b=data[i*3+2],w=r+g+b>(id==='5'?90:42)?1:0;a[i*4]=r*w;a[i*4+1]=g*w;a[i*4+2]=b*w;a[i*4+3]=w}
// the two outer texels of every piece were mixed with black while denoising: take their colour from just inside
{const D=new Uint8Array(n*n).fill(9);for(let i=0;i<n*n;i++)if(!a[i*4+3])D[i]=0;for(let k=1;k<=2;k++)for(let y=1;y<n-1;y++)for(let x=1;x<n-1;x++){const i=y*n+x;if(D[i]===9&&(D[i-1]===k-1||D[i+1]===k-1||D[i-n]===k-1||D[i+n]===k-1))D[i]=k}
const src=a.slice();for(let y=4;y<n-4;y++)for(let x=4;x<n-4;x++){const i=y*n+x;if(D[i]!==1&&D[i]!==2)continue;let best=99,bi=-1;for(let v=-4;v<=4;v++)for(let u=-4;u<=4;u++){const j=i+v*n+u,d=u*u+v*v;if(D[j]===9&&d<best){best=d;bi=j}}if(bi>=0)for(let c=0;c<3;c++)a[i*4+c]=src[bi*4+c]}}
L.push([a,n]);while(n>1){const m=n>>1,b=new Float32Array(m*m*4);for(let y=0;y<m;y++)for(let x=0;x<m;x++)for(let c=0;c<4;c++)b[(y*m+x)*4+c]=a[(2*y*n+2*x)*4+c]+a[(2*y*n+2*x+1)*4+c]+a[((2*y+1)*n+2*x)*4+c]+a[((2*y+1)*n+2*x+1)*4+c];
for(let i=0;i<m*m;i++){const w=b[i*4+3];if(w>1){for(let c=0;c<4;c++)b[i*4+c]/=w}}a=b;n=m;L.push([a,n])}
for(let k=L.length-2;k>=0;k--){const [f,s]=L[k],[p,m]=L[k+1];for(let y=0;y<s;y++)for(let x=0;x<s;x++){const i=(y*s+x)*4;if(f[i+3]===0){const j=((y>>1)*m+(x>>1))*4;for(let c=0;c<4;c++)f[i+c]=p[j+c]}}}
const [f,s]=L[0],o=Buffer.alloc(s*s*3);for(let i=0;i<s*s;i++)for(let c=0;c<3;c++)o[i*3+c]=Math.min(255,Math.round(f[i*4+c]/(f[i*4+3]||1)));
await sh(o,{raw:{width:s,height:s,channels:3}}).webp({quality:id==='5'?93:88}).toFile(`models/w${id}.webp`);console.log(id,'ok')}})()
