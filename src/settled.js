const fs=require('fs'),bg=fs.readFileSync('street.rgb'),raw=fs.readFileSync('twins'),W=480,H=270,O=Buffer.alloc(W*H*3)
const {sin,cos,min,max,round:R,floor,PI,abs}=Math,cl=x=>min(1,max(0,x)),sm=x=>(x=cl(x),x*x*(3-2*x)),mix=(a,b,k)=>a+(b-a)*k
let seed=25,rand=()=>((seed=16807*seed%2147483647)/2147483647)
let snow=Array.from({length:390},()=>[rand()*530,rand()*300,rand(),rand()*10])
const ink=0x24172b,cream=0xfff0d9

let HQ=false
const screen=Buffer.alloc(W*H*12),rent=fs.readFileSync("rent.raw"),paid=fs.readFileSync("paid.raw")
function pixel(x,y,c,a=1){if(x<0||y<0||x>=960||y>=540)return;let i=(y*960+x)*3;for(let h=0;h<3;h++)screen[i+h]=R(mix(screen[i+h],(c>>(16-8*h))&255,a))}
function px(x,y,c,a=1){x=R(x);y=R(y);if(x<0||x>=W||y<0||y>=H)return;if(HQ){for(let i=0;i<4;i++)pixel(x*2+i%2,y*2+(i>>1),c,a);return}let k=(y*W+x)*3;for(let l=0;l<3;l++)O[k+l]=R(mix(O[k+l],c>>(16-8*l)&255,a))}
function oval(x,y,w,h,c,a=1){for(let j=-floor(h);j<=h;j++){let d=R(w*Math.sqrt(1-(j/(h+.3))**2));for(let i=-d;i<=d;i++)px(x+i,y+j,c,a)}}
function line(x,y,X,Y,c,w=1){let n=R(Math.hypot(X-x,Y-y))||1;for(let i=0;i<=n;i++)oval(mix(x,X,i/n),mix(y,Y,i/n),w,w,c)}
function inside(x,y,p){let e=false;for(let i=0,j=p.length-2;i<p.length;j=i,i+=2)if((p[i+1]>y)!=(p[j+1]>y)&&x<(p[j]-p[i])*(y-p[i+1])/(p[j+1]-p[i+1])+p[i])e=!e;return e}
// 在 920 × 610 的同框原画上分离锅、猎帽、捧碗的鳍和手杖等部件。
const layers={}
function put(id,x,y,c){let l=layers[id]??={buf:new Uint32Array(920*610),left:920,right:0,top:610,end:0};l.buf[y*920+x]=c;l.left=min(l.left,x);l.right=max(l.right,x);l.top=min(l.top,y);l.end=max(l.end,y)}
for(let y=0;y<610;y++)for(let x=0;x<920;x++){
let k=(920*y+x)*4;if(raw[k+3]<120)continue
let c=raw.readUIntBE(k,3)||1
if(x<328){if(x>313&&y>453)continue;
if(y<329&&y<319+abs(x-199)*.085){put('pot',x,y,c);if(y>311&&abs(x-198)<69)put('kid',x,y,0x354e91);continue}
if(inside(x,y,[133,495,161,489,161,473,193,462,248,462,275,475,277,489,295,495,294,526,261,535,194,536,180,527,142,540])){put('dish',x,y,c);if(x>281)continue;c=x>274?0x24172b:0xffefdf}
put('kid',x,y,c)
}else{
if(y>450&&x<383)continue
if(inside(x,y,[312,338,411,335,443,345,452,374,480,403,474,449,324,465])){put('arm',x,y,c);continue}
if(x>753&&y>327&&y>380-(x-755)*.62&&!(y>400&&x<767)){put('cane',x,y,c);continue}

if(y<225&&x>430&&x<673&&inside(x,y,[430,0,674,0,674,133,615,155,603,140,573,151,490,224,430,224])){put('hat',x,y,c);continue}
put('sir',x,y,c)
}}
// 将部件按锚点、缩放和旋转投到画面，返回原画坐标到场景坐标的映射。
function sprite(id,X,Y,ax,ay,s,h=s,rot=0){
let l=layers[id],a=cos(rot),b=sin(rot)
let points=[l.left,l.right].flatMap(x=>[l.top,l.end].map(y=>[X+(x-ax)*s*a-(y-ay)*h*b,Y+(y-ay)*h*a+(x-ax)*s*b]))
let x0=max(0,floor(min(...points.map(p=>p[0]))-1)),x1=min(W-1,max(...points.map(p=>p[0]))+1),y0=max(0,floor(min(...points.map(p=>p[1]))-1)),y1=min(H-1,max(...points.map(p=>p[1]))+1)
for(let j=y0;j<=y1;j+=.5)for(let i=x0;i<=x1;i+=.5){
let u=R(ax+((i-X)*a+(j-Y)*b)/s),v=R(ay+((j-Y)*a-(i-X)*b)/h)
if(u<0||u>=920)continue;let c=l.buf[v*920+u];if(c)pixel(i*2,j*2,c)}
return (u,v)=>[X+(u-ax)*s*a-(v-ay)*h*b,Y+(v-ay)*h*a+(u-ax)*s*b]
}
function fish(x,y,s,rot){
let art=['      kk         ','    kkbbkk      k','  kkcwwccc kk  kbk',' kcwwwwccccbbkkcbk','kwkkwcccccbbccbbk','kwkkccwccbbbcbbk','kwwccwwwwwccckcbk',' kwppwwwwwwkk kcbk','  kkkppppkk    kbk','     kkkk       k']
let pal={k:ink,c:0x57d6df,w:0xfff4c4,b:0x3572a9,p:0xf08e51}
for(let j=-25;j<=25;j++)for(let i=-25;i<=25;i++){let c=art[floor(5+(j*cos(rot)-i*sin(rot))/s)]?.[floor(9+(i*cos(rot)+j*sin(rot))/s)];if(pal[c])px(x+i,y+j,pal[c])}
}
function heart(x,y,s){
let a=[' kk  kk ','krrkkrrk','kwrrrrrk','krrrrrrk',' krrrrk ','  krrk  ','   kk   ']
for(let j=0;j<7*s;j++)for(let i=0;i<8*s;i++){let c=a[floor(j/s)]?.[floor(i/s)];if(c&&c!=' ')px(x+i-4*s,y+j-3*s,c=='k'?ink:c=='r'?0xff5962:cream)}
}
function gleam(x,y,r){if(r<1)return;line(x-r,y,x+r,y,0xffc13f,.1);line(x,y-r,x,y+r,0xffc13f,.1);oval(x,y,r*.4,r*.4,0xfffcc4)}
function bubble(x,y,f,kind,t){
if(f<.1)return
for(let [w,c] of [[2,ink],[0,cream]]){oval(x-5,y+19*f,3*f+w,3*f+w,c);oval(x,y,23*f+w,15*f+w,c)}
if(f<.8)return
if(kind==0)fish(x,y,1.65,0)
if(kind==1)for(let i=0;i<3;i++)oval(x-9+i*9,y-2*sin(t*7-i),2,2,ink)
if(kind==2)heart(x,y,2.6)
}
// n 为从 0 开始的帧号，动作关键帧的时间单位为秒。
function frame(n){
HQ=false;let t=n/25,K=(...p)=>{for(let i=2;i<p.length;i+=2)if(t<p[i])return mix(p[i-1],p[i+1],sm((t-p[i-2])/(p[i]-p[i-2])));return p.at(-1)},P=(a,b,c)=>K(a,0,b,1,c,0),A=(a,b)=>sm((t-a)/(b-a))
let x=63+51*A(.38,1.46)+19*A(3.82,4.29),X=289
let zoom=1.12+.09*A(0,9)
for(let j=0;j<H;j++)for(let i=0;i<W;i++){
let l=(R(360+(j-135)*2.666/zoom)*1280+R(510+(i-240)*2.666/zoom))*3
let v=.82-.15*((i-238)**2/57600+(j-135)**2/18225)
let h=(j*W+i)*3
O[h]=bg[l]*v;O[h+1]=bg[l+1]*v;O[h+2]=bg[l+2]*v+8}
function flakes(start,end){for(let i=start;i<end;i++){let [a,b,d,p]=snow[i];let u=(a+1060-(9+21*d)*t+8*sin(t*2+p))%530-25,v=(b+(16+d*32)*t)%300-15;oval(u,v,i>=365?1:0,i>=365?1:0,0xe1f4ff,.25+.4*d)}}
flakes(0,365)
let ground=230
oval(X,ground,97,11,0x0e1426,.62);oval(X,ground,71,7,0x120e19,.5)
let hop=0,squash=0
for(let [a,b,d] of [[.38,.88,17],[.95,1.45,14],[3.88,4.28,13],[7.33,7.83,22],[9.73,10.09,9]]){
let u=cl((t-a)/(b-a));hop+=4*u*(1-u)*d;squash+=.094*P(a-.16,a-.04,a+.05)+.13*P(b-.06,b+.05,b+.2)-.06*P(a,a+.1,b)}
oval(x,ground,51-hop*.6,6,0x101325,.64)

let offer=K(0,0,1.68,0,1.99,1,2.14,.76,2.35,.9,3.19,.81,3.61,0,4.26,0,4.58,1,4.76,.8,5.08,1,5.3,0,7.05,0,7.55,.6,8,0)
for(let j=0;j<H;j++)for(let i=0;i<W;i++){let c=O.readUIntBE((j*W+i)*3,3);for(let d=0;d<4;d++)screen.writeUIntBE(c,((2*j+(d>>1))*960+i*2+d%2)*3,3)}
HQ=true

let k=.361,ks=k*(1+squash),kh=k*(1-squash+.016*sin(t*4)),Y=ground-hop
let look=K(0,0,2.7,0,3.09,1,3.51,1,3.86,0)
let hit=K(8,0,8.13,1,8.32,-.23,8.5,.2,8.7,0)
let nod=P(3.6,3.96,4.36)+hit*3.7,bend=P(4,4.4,4.91)
let sh=k*(1+.012*sin(t*3)-.048*nod-.035*bend+.029*look),lean=.041*look-.027*nod-.03*bend
sprite('cane',X+221*k,ground,777,583,k,k)
if(t>=8.01){let ty=ground-388*sh;oval(X,ty,21,17,0xff8e21)}
const big=sprite('sir',X,ground,556,584,k,sh,lean)

let [hatX,hatY]=big(540,155)
if(t<8.01)sprite('hat',hatX,hatY,540,155,k,sh,lean)

let shut=max(P(2.68,2.79,2.93),P(3.84,3.96,4.09),P(7.99,8.11,8.31),P(9.24,9.35,9.47))
let aim=K(0,0,2.42,0,2.6,1,3.35,1,3.6,0,7.37,0,7.7,.92,8.5,.92,8.79,0)
let up=K(0,0,3.65,0,4,1,4.8,1,5,0,7.3,0,7.65,-1,8.53,-1,8.98,0)
eyes(big,'sir',shut,aim,up,0)
let [mx,my]=big(557,393)
if(t<1.65||look>.17||t>5.2){oval(mx,my,6,5,0xff831a);line(mx-4,my,mx,my+(t>7?-2:1),ink,.65);line(mx,my+(t>7?-2:1),mx+4,my,ink,.65)}
let [ax,ay]=big(454,381)
let angle=K(0,0,2.62,0,3.01,.26,3.31,-.15,3.94,-1.15,4.25,-1,4.77,.21,4.95,.13,7.1,.13,7.5,-.32,8.1,.92,8.4,.36,8.7,.24,10,.04)
oval(ax,ay,10,10,0xef651b)
const arm=sprite('arm',ax,ay,454,381,k,k,angle)
if(t>=7.36){let h=Y-266*kh;oval(x,h,26,10,ink);oval(x,h+1,24,9,0x4160a5);line(x-9,h-5,x-1,h-7,0x6085c6,1);line(x,h-7,x+4,h-12,ink,2);line(x,h-6,x+4,h-11,0x4160a5,1)}
let kid=sprite('kid',x,Y,194,585,ks,kh)
let [hx,hy]=kid(198,319)

let capHop=5*P(.83,.93,1.05)+4*P(1.4,1.52,1.66)+4*P(4.26,4.35,4.51)

let fly=cl((t-7.36)/.68)
let [tx,ty]=big(550,212)
if(t<7.36)sprite('pot',hx,hy-capHop,198,319,k,k,.012*hop-.013*capHop)
else {
let g=cl((t-8.04)/1.02)
if(t>=8.04)sprite('hat',mix(278,hx,g),mix(55,hy-2,g)-100*g*(1-g),540,155,k*.91,k*.91,2*PI*g)
let scale=k*(1+.36*fly)
sprite('pot',mix(134,tx,fly),mix(126,ty,fly)-214*fly*(1-fly)-8*P(8.14,8.26,8.48),198,319,scale,scale,fly*PI*2+.09*hit)
}
let blank=K(5.15,0,5.56,.51,7.24,.51,7.33,0,8.18,0,8.62,.46)
eyes(kid,'kid',max(P(.82,.91,1.03),P(3.48,3.57,3.7),P(5.52,5.63,5.75),P(7.24,7.35,7.55),P(9,9.12,9.25)),K(0,.3,4.49,.3,4.8,0,6,0,6.15,.63,7.38,.63,7.78,.35),K(0,0,4.45,0,4.76,1,6.02,1,6.2,0,7.35,0,7.72,-.6),blank)
if(t>5.24){let [u,v]=kid(228,420);oval(u,v,4,2,0xffefdf);line(u-2,v,u+2,v,ink,0)}
let [dx,dy]=kid(216,485);dx+=offer*11;dy-=offer*10-3*P(7.73,7.82,7.98)
let dish=sprite('dish',dx,dy,216,485,k+.043*offer,k+.018*offer)
let [fx,fy]=arm(348,420)

let paper=K(4.14,0,4.56,1,7.42,1,7.91,0)
if(paper>.04){
let cx=fx-3,cy=fy+31*paper
function rect(x,y,w,h,c){for(let j=R(y);j<y+h;j++)for(let i=R(x);i<x+w;i++)px(i,j,c)}
rect(cx-36,cy-32*paper,72,64*paper,ink)
rect(cx-34,cy-32*paper+2,68,64*paper-4,0xffebbc)
rect(cx-38,cy-32*paper,76,4,0x712b2d)
if(paper>.85){textLabel(rent,cx,cy-13,0x9f1f23);for(let i=0;i<3;i++)rect(cx-25,cy+2+i*6,37-i*3,2,0x9f765a)
rect(cx+10,cy+6,17,17,0xba3330);rect(cx+12,cy+8,13,13,0xffebbc);rect(cx+15,cy+11,7,7,0xba3330)}
}
bubble(x+8,63,K(1.54,0,1.82,1,2.73,1,2.94,0),0,t)
bubble(401,77,K(2.82,0,3.02,1,3.61,1,3.88,0),1,t)
if(t>5.78&&t<7.19){for(let i=0;i<3;i++)if(t>5.78+.32*i){oval(114+12*i,73,3,3,ink);oval(114+12*i,73,2,2,cream)}}
if(t>=8.04&&t<8.42)for(let j=0;j<9;j++){let a=2*PI*j/9;gleam(tx+cos(a)*(40+50*(t-8)),ty-8+sin(a)*30,6*(1-A(8.1,8.42)))}
if(t>9.42){oval(x,55,48,17,ink);oval(x,55,46,15,cream);textLabel(paid,x,55,ink)}
flakes(365,390)

if(n>=116&&n<179){
let zoom=n<137?1.55:n<155?2.35:1.91
let cx=n<137?210:n<155?136:213,cy=n<137?170:n<155?152:137
const q=Buffer.alloc(screen.length)
for(let j=0;j<540;j++)for(let i=0;i<960;i++){
let u=R(cx*2+(i-480)/zoom),v=R(cy*2+(j-270)/zoom)
q.writeUIntBE(screen.readUIntBE((v*960+u)*3,3),(j*960+i)*3,3)}
fs.writeSync(1,q)
}else fs.writeSync(1,screen)
}
for(let i of (process.argv.length>2?process.argv.slice(2).map(Number):Array.from({length:280},(_,i)=>i)))frame(i)
function textLabel(arr,x,y,c){for(let i=0;i<120;i++)for(let j=0;j<36;j++)if(arr[j*120+i]>100)pixel(R(x*2)+i-60,R(y*2)+j-18,c)}
// 分别控制闭眼程度、横向视线、纵向视线和半睁的眼皮。
function eyes(map,id,shut,aim,down,blank){
let kid=id==='kid'
for(let [x,y,w,h,sign] of (kid?[[179,389,28,21,-1],[254,384,20,21,1]]:[[512,292,32,34,-1],[612,317,33,17,1]])){
let [X,Y]=map(x,y),ratio=(map(x,y+100)[1]-Y)/36.1,r=kid?16:sign<0?19:16
let gx=kid?(sign<0?4:0)+aim*8:-7+aim*14
let gy=kid?-3+down*9:down*9
for(let j=-32;j<=30;j++)for(let i=-32;i<=32;i++){
let a=i/.72,b=j/.72/ratio,dx=a/w
if(abs(dx)>1.14)continue
let curve=Math.sqrt(max(0,1-dx*dx)),top=-h*(sign>0&&!kid?.81+.12*curve:curve)+dx*(kid?-4:sign<0?-2:-4),bottom=h*curve
let lid=mix(top,mix(top,bottom,.63),blank)
lid=mix(lid,bottom*.45,shut)
let base=mix(bottom,bottom*.45,shut)
let c=0
if(b>=top-2&&b<=bottom+2&&abs(dx)<1)c=kid?0xffefdf:0xff8016
if(b>=lid&&b<=base&&abs(dx)<1){
c=b<lid+5?0xe1cad2:0xfff9f9
let u=(a-gx)/r,v=(b-gy)/(kid?21:sign<0?27:20),d=u*u+v*v
if(d<1.07){
c=kid?0x101e47:0x401526
if(d<.84)c=(kid?[0x172555,0x243f83,0x436dba,0x75bfe7,0xb0e9ff]:[0x401628,0x792633,0xb94b1f,0xf29922,0xffdf6c])[min(4,max(0,floor((v+.7)*3)))]
if(u*u*4+v*v*2.4<1)c=kid?0x0d1940:0x300e1d
if((u+.29)**2+(v+.39)**2<.068||((u-.44)**2+(v-.4)**2<.021))c=0xffffff
}
if(b>base-2)c=0x441c2b
}
if(abs(dx)<=1&&b>=lid-3&&b<lid+2)c=ink
if(shut>.1&&abs(dx)<1&&b>base&&b<=bottom+2)c=kid?0xffefdf:0xff8016
if(!kid&&sign<0&&b>23&&a>-4&&a<19||!kid&&sign>0&&b>7&&a< -19)continue
if(shut>.1&&!kid&&sign<0&&a< -4&&a> -27&&b>base&&b<31)c=0xff8016;if(c){pixel(R(X*2)+i,R(Y*2)+j,c)}
}
}}
