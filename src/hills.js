// 在 136 × 144 的像素网格上绘制远山，云朵与呼吸同步循环。
const fs=require("fs"),{sin,cos,floor,PI}=Math,w=136,h=144,b=Buffer.alloc(w*h*3)
for(let n=0;n<90;n++){
let t=2*PI*n/90
for(let i=0;i<w;i++)for(let j=0;j<h;j++){
let q=1.2*sin(i*.34)+.7*sin(i*.92)+.44*sin(i*2.7)
let c=[0x95c6cd,0xaed6d7,0xc7e3dc,0xe0eddd,0xffefd2][Math.min(4,floor(j/15))]
if((i-116)**2+(j-27)**2<100)c=0xfff8df
for(let [x,y,r] of [[10,25,17],[122,35,14],[2,42,20],[130,20,7]]){
let a=i-x-1.5*sin(t+x)
if(a*a/r/r+(j-y)**2/3<1||(a+4)**2/(r*.45)**2+(j-y+1)**2/10<1)c=0xfffae6}
if(j>70+sin(i*.105+3)*17+q)c=0xb4d4c7
if(j>89+cos(i*.135+2)*13+q*1.5)c=0x90bcb2
if(j>108+sin(i*.095+4)*14+q)c=0x649f99
if(j>127+sin(i*.11+3)*15+q*2)c=0x407c7e
b.writeUIntBE(c,(j*w+i)*3,3)
}
fs.writeSync(1,b)}
