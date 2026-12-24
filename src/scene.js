const fs=require('fs'),b=fs.readFileSync('street.rgb'),a=fs.readFileSync('actor.rgb'),o=Buffer.alloc(640*360*3)
const {sin,cos,exp,round:R,min,max,floor}=Math
function sm(x){x=min(1,max(0,x));return x*x*(3-2*x)}
let seed=27;function rnd(){seed=seed*16807%2147483647;return seed/2147483647}
let flakes=Array.from({length:610},(_,j)=>[rnd()*700,rnd()*400,rnd()*7,j<510?.24+rnd()*.65:1+rnd()])
function dot(x,y,r,alpha,c=[221,237,255]){
for(let j=R(y-r);j<=R(y+r);j++)for(let i=R(x-r);i<=R(x+r);i++){
if(i<0||i>639||j<0||j>359)continue
let h=alpha*min(1,max(0,1.25-((j-y)**2+(i-x)**2)/(r+.55)**2))
for(let k=0,l=(640*j+i)*3;k<3;k++)o[l+k]+=h*(c[k]-o[l+k])
}}
for(let n of (process.argv.length>2?process.argv.slice(2).map(Number):Array.from({length:250},(_,i)=>i))){
let t=n/25,p=sm((t-.2)/5.45),z=1+1.99*p+.12*sm((t-5.6)/4),cx=320+66*p,cy=180+72*p+17*sin(p*Math.PI)
let x=320+(386-cx)*z,y=180+(289-cy)*z,q=z*.99
for(let j=0;j<360;j++){
let v=R(2*(cy+(j-180)/z)),h=640*j*3
for(let i=0;i<640;i++){
let u=R(2*(cx+(i-320)/z)),l=(1280*v+u)*3,dx=(i-x)/q,dy=(j-y)/q
let s=1-.18*((i-320)**2/110000+(j-180)**2/39000)-.52*max(0,1-dx*dx/3070-dy*dy/120)
let gl=max(0,1-((u-914)**2+(v-100)**2)/55000)*(.9+.1*sin(9*t))
for(let k=0;k<3;k++)o[h++]=min(255,s*b[l+k]+gl*(3-k)*7)
}}
function snow(start,end){for(let j=start;j<end;j++){
let [xx,yy,f,d]=flakes[j]
let sx=(xx+1400-d*(28*t+12*sin(t*2+f)+10*sm((t-1)/2))+(xx-350)*p*.26*d)%700-30,sy=(yy+t*39*d+400+(yy-190)*.18*p*d+5*sin(t+f))%400-20
dot(sx,sy,d*.97,(.56+.34*sin(f+2*t))*(d>1.65?.5:1))
}}
snow(0,510)
for(let j=max(0,R(y-85*q));j<min(360,y+7*q);j++)for(let i=R(x-46*q);i<x+46*q;i++){
let u=R((i-x)/q+84),v=R((j-y)/q+140),l=(n*168*168+v*168+u)*3,h=(640*j+i)*3
if(!a[l])continue
let warm=max(0,(u-65)/60),edge=(!a[l-504]||!a[l+3])?1:0
o[h]=min(255,a[l]*(.73+.3*warm)+warm*(18+edge*106))
o[h+1]=min(255,a[l+1]*(.84+.08*warm)+warm*(5+edge*61))
o[h+2]=min(255,a[l+2]*(.96-.21*warm)+12+edge*16)
}
for(let start of [1.02,4.28,7.42]){let g=(t-start)/1.21;if(g<0||g>1)continue
for(let m=0;m<6;m++)dot(x-q*(5+g*(27+m*2)),y-q*(24+g*(5+2*m)+sin(m)),q*(1+g*6),.11*sin(g*Math.PI))}
snow(510,610)
fs.writeSync(1,o)
}
