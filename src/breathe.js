// 每次呼吸 90 帧。下方 lift 控制起伏幅度，单位为像素。
const lift = 56
const fs=require('fs'),src=fs.readFileSync('hat.src'),W=816,H=864,frame=Buffer.alloc(W*H*4),{abs,round,cos,sin,PI,min,max}=Math
const smooth=x=>(x=max(0,min(x,1)),x*x*(3-2*x))
function air(x){let t=(x+1)%1;return .5-.5*cos(PI*(t<.433?t/.433:(1-t)/.567))}
for(let n=0;n<90;n++){
  // 胸口先鼓起，帽檐、发梢和鳍依次跟随。
let t=n/90,face=air(t),chest=air(t+.038),brim=air(t-.038),tip=air(t-.074),arm=air(t-.06)
frame.fill(0)
for(let y=0;y<H;y++){
let v=y-68+round(lift*face)
let top=smooth((400-v)/130),width=chest*15*smooth((v-515)/178)*(1-smooth((v-779)/185))
for(let x=0;x<W;x++){
let r=abs(x-408),dir=Math.sign(x-408)
let flipper=smooth((r-224)/78)*smooth((v-506)/125),lock=smooth((r-111)/55)*(1-smooth((r-224)/48))*smooth((v-550)/145)
let dy=lift*face*(1-smooth((v-547)/412))+top*lift*(brim-face)+lock*15*(tip-face)+flipper*(24*arm-6*face)
let sy=y-68+round(dy),sx=x+4-dir*round(width*smooth((r-47)/159)+lock*9*(tip-.5)+flipper*9*arm)
if(sy<0||sy>=1024||sx<0||sx>=768)continue
let k=(sy*768+sx)*4
if(src[k+3]<140)continue
let i=(W*y+x)*4
frame.writeUInt32LE(src.readUInt32LE(k),i);frame[i+3]=255
}}
fs.writeSync(1,frame)
}
