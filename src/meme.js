const fs=require('fs'),W=168,H=168,buf=Buffer.alloc(W*H*3),{sin,cos,PI,round:R,abs,min,max,sqrt}=Math
const ink=0x251d35,nav=0x192758,blue=0x5579c6,dark=0x34549c,sky=0x82aaf2,ice=0xa4e1ff,white=0xfff6e9,shade=0xead7d5,pink=0xffa7a3,black=0x180f25
let X,Y,S,T
function set(x=0,y=0,s=1,t=1){X=R(x);Y=R(y);S=s;T=t}
function line(a,b,y,c){if(y<0||y>=H)return;for(let j=3*(y*W+max(0,a)),end=3*(y*W+min(W,b+1));j<end;j+=3){buf[j]=c>>16;buf[j+1]=c>>8;buf[j+2]=c}}
function box(x,y,w,h,c){let a=R(X+x*S),b=R(X+(x+w)*S),d=R(Y+y*T),e=R(Y+(y+h)*T);for(let j=min(d,e);j<max(d,e);j++)line(min(a,b),max(a,b)-1,j,c)}
function oval(x,y,w,h,c){x=R(X+x*S);y=R(Y+y*T);w=abs(w*S);h=abs(h*T);for(let j=-Math.floor(h);j<=h;j++){let d=Math.floor(w*sqrt(1-(j/(h+.22))**2)+.26);line(x-d,x+d,y+j,c)}}
function poly(c,...p){let xs=[],ys=[];for(let k=0;k<p.length;k+=2){xs.push(R(X+S*p[k]));ys.push(R(Y+T*p[k+1]))}
for(let j=min(...ys);j<max(...ys);j++){let a=[];for(let k=0,l=xs.length-1;k<xs.length;l=k++){if((ys[k]>j)!=(ys[l]>j))a.push(R(xs[k]+(j+.5-ys[k])*(xs[l]-xs[k])/(ys[l]-ys[k])))}a.sort((a,b)=>a-b);for(let i=0;i<a.length;i+=2)line(a[i],a[i+1]-1,j,c)}}
function stroke(c,w,...p){for(let i=2;i<p.length;i+=2){let a=p[i-2],b=p[i-1],u=p[i]-a,v=p[i+1]-b,n=Math.ceil(Math.hypot(u,v)*1.4)||1;for(let j=0;j<=n;j++)oval(a+u*j/n,b+v*j/n,w,w,c)}}
const clamp=x=>min(1,max(0,x)),mix=(a,b,t)=>a+(b-a)*t,smo=x=>(x=clamp(x),x*x*(3-2*x))
function key(t,...p){for(let i=2;i<p.length;i+=2)if(t<p[i])return mix(p[i-1],p[i+1],smo((t-p[i-2])/(p[i]-p[i-2])));return p.at(-1)}
function star(x,y,r,c){if(r<1)return;set(x,y);poly(c,0,-r,1, -1,r,0,1,1,0,r,-1,1,-r,0,-1,-1);box(-1,-1,2,2,c)}
function room(t){
set();box(0,0,W,H,0xffefd4)
for(let y=2;y<112;y+=16)for(let x=(y%32==2?2:10);x<168;x+=16){box(x,y,2,2,0xffdfbf)}
box(0,108,168,8,0xfffaf0);box(0,115,168,2,0xeeb699);box(0,117,168,51,0xffdbb6)
for(let j=0,y=117;j<3;j++){let h=12+j*6;for(let k=-5;k<5;k++)if((j+k)%2==0)poly(0xffcba8,84+k*(32+6*j),y,84+(k+1)*(32+6*j),y,84+(k+1)*(38+6*j),y+h,84+k*(38+6*j),y+h);y+=h}
oval(84,140,68,18,0xe89682);oval(84,139,68,17,0xffb09a);oval(84,139,64,15,0xffe4be);oval(84,139,61,14,0xffbea6)
for(let i=0;i<6;i++)star([17,147,29,136,13,154][i],[36,21,13,53,87,93][i]+sin(t*2+i),3+sin(t*3+i*2),i%2?0xffcd83:0xffffff)
}
function pot(x,y,q,flip,stretch=1){
set(x,y,q,q*stretch)
let d=cos(flip*PI),h=abs(d),inside=sin(flip*PI)
if(h>.09){
set(x,y,q,q*stretch*d)
for(let [c,a,b] of [[ink,0,0],[0x565574,1.6,1.5],[0x9294b0,4,1.5]]){
poly(c,-20+a,0,-19+a,-8,-16+a,-14,-11+a,-18+b,11-a,-18+b,16-a,-14,19-a,-8,20-a,0)}
poly(0xd1cfda,-3,0,-3,-10,0,-15,9,-16,12,-12,14,0)
box(-11,-16,22,1,white);box(3,-14,6,2,white);box(6,-11,2,6,white);box(9,-5,2,2,white)
}
set(x,y,q,q)
let b=2.2+inside*10+(2.35*smo((flip-.85)/.15))
oval(0,0,25,b+.5,ink);box(-23,-1,46,2,0xe0dfe9);box(-15,-1,10,1,0x9697b1);box(-3,-1,16,1,0xffffff)
if(b>3){oval(0,0,22,b-1,0xceccdb);oval(0,-.3,20,b-2,0x595575);oval(1,0,15,max(.4,b-3.3),0x85849d);box(-16,1,11,1,white)}
}
function frame(i){let t=6+i/20;
room(t)
let K=(...p)=>key(t,...p),A=(a,b)=>smo((t-a)/(b-a)),P=(a,b,c)=>K(a,0,b,1,c,0)
let sit=A(2.55,2.97),cry=A(5.08,5.88),beg=0,sob=0

let z=(...p)=>key(i,...p)
let first=z(8,0,10,-.24,12,1,14,.78,17,0),second=z(17,0,19,-.26,21,1,23,.82,26,0),slam=z(26,0,29,-.32,32,1,34,.88,36,1,38,.88,40,1,45,0)
beg=first+second+slam*1.39
cry=z(8,0,12,.76,21,1,41,1,46,0)
sob=z(25,0,29,1,31,0)
let crouch=K(0,0,.54,-2,.94,4,1.15,0,1.49,8,1.72,-5,1.92,0,2.14,9,2.38,-8,2.56,-3,2.96,13,3.19,-6,3.38,4,3.56,0,3.83,7,4.04,-3,4.24,1,4.45,0,4.86,4,5.26,2,5.65,-2,6,0)+sob*3-3*beg+cry*sin(t*5)*1.1
let base=139-8*P(2.26,2.46,2.83)-3*P(3.02,3.17,3.34),y=base-48+10*sit+crouch,x=84+R(-5*first+5*second+slam*2*sin(i*2))
let s=1+.009*crouch,u=1-crouch/(sit?42:50),dip=P(4.36,4.86,5.48)
set();oval(84,140,39+sit*7+crouch*.35,6,0xd8837b)
for(let side of [-1,1]){
set(x,y,side*s,u)
if(side==1){poly(ink,14,29,29,28,32,41,18,38);poly(dark,16,31,28,30,30,39,19,36)}
if(sit<.6){oval(14,44,8,4.6,ink);oval(14,44,6.5,3,dark);oval(16,44,4,3,blue);box(16,46,1,2,nav)}
}
set(x,y,s,u)
let end=43-5*sit
oval(0,(end-25)/2,30.5,(end+25)/2,ink);oval(0,(end-25)/2,29,(end+25)/2-1.6,dark)
oval(0,6,28.6,29,blue)
oval(0,(end-17)/2,24,(end+17)/2-1.5,shade);oval(0,(end-19)/2,24,(end+19)/2-5,white)
let fluff=K(0,0,1.6,0,1.8,1.3,1.99,.67,2.22,1,2.38,1.35,2.63,.94,2.95,.45,3.22,1.2,3.46,.87,3.65,1)-sob*.24
oval(0,-10,28,20,ink);oval(0,-10,26.4,18.5,blue)
if(fluff>.1){let a=-27-6*fluff;poly(ink,-9,-27,-9,a,0,a+2,7,a-1,6,-26);poly(blue,-8,-24,-9,a+2,0,a+5,5,a+1,3,-24);box(-6,a+4,4,2,0x678bd4)}
oval(0,1+dip*2,21,16,white)
for(let sign of [-1,1]){
set(x,y,s*sign,u)
let wag=sin(t*5)*1.4+crouch*.3
poly(ink,23,-10,30,-8,39, -3+wag,36,3+wag,23,4)
poly(white,24,-7,37,-2+wag,34,1+wag,24,2)
poly(blue,24,-8,30,-6,37,-2+wag,24,-1+wag)

poly(nav,24,-15,28,-9,27,4,24,9,18,10,20,5,18,-5,10,-10,6,-15,6,-17)
poly(dark,24,-16,26,-9,25,4,23,7,20,8,21,4,20,-6,11,-12,6,-17)
poly(blue,22,-19,25,-12,24,3,22,5,22,-5,18,-10,12,-13,5,-18)
poly(0x678bd4,15,-19,21,-16,23,-11,23,-7,20,-11,16,-13)
box(16,-16,3,2,0x7697dc)
}
let shut=max(P(.62,.7,.81),P(1.27,1.49,1.74),P(2.8,2.95,3.16),P(3.69,3.84,4.05),P(5.1,5.24,5.49),sob*.88)
for(let sign of [-1,1]){
set(x,y+R(dip*3),s*sign,u)
oval(15,6,3.8+cry,1.8+cry,pink)
box(14,6,1,1,white);box(16,6,1,1,white)
let e=1-shut
if(e>.19){
oval(10,0,4.7,5.7*e,nav);oval(10,-1,4.5,4.5*e,0x132051)
oval(10,2*e,4,3*e,0x395ba8);oval(10,3*e,2.7,1.3*e,ice)
if(e>.48){oval(9,-3*e+dip,1+cry*.55,1+cry*.55,0xffffff);if(cry>.35)box(12,0,1.5,1.5,0xffffff)}
}
stroke(black,1,6,-4*e,9,-5*e,14,-5*e+cry*2,17,-3*e+cry*2)
stroke(ink,.65,7,-7-cry,12,-7+cry*2)
oval(7,8,5,2,nav);oval(5,6.5,3.6,2.4,nav);oval(5,6.5,2.7,1.6,blue);oval(8,7,3.4,1.5,blue)
if(cry>.03){let j=5*e;oval(11,j,4.6*cry,cry*1.5,0x539de1);oval(11,j-.3,4*cry,cry,0x89ecff);box(10,j-1,3,1,0xffffff)
let len=cry*(8+sin(9*t+sign)*2);stroke(0x56aaef,1.75,14,j,15,j+len);stroke(0x99edff,1.1,14,j,15,j+len);box(14,j+2,1,3,0xffffff)}
}
set(x,y+R(dip*3),s,u)
if(cry>.05){let m=cry*(1.6+max(0,beg)*1.8+sob*1.45);oval(0,11,3.5*cry,m,ink);oval(0,11.5,2.5*cry,m*.68,0x882f52);oval(0,12+.4*m,2*cry,m*.34,pink)}

let tip=R(.12*crouch+.5*sob)
poly(nav,-9,-17,-6,-19,9,-18,7,-10,6,tip,1,-2+tip,-2,-5+tip,-2,-3+tip,-6,-6+tip,-9,-12)
poly(dark,-8,-19,8,-19,6,-11,5,-2+tip,1,-4+tip,-4,-10,-3,-6+tip,-6,-9)
poly(blue,-10,-21,9,-21,6,-13,4,-4+tip,0,-8,-3,-14,-4,-9,-7,-13)
poly(0x678bd4,-5,-17,4,-17,4,-13,2,-8,-1,-11,-2,-14,-5,-13)
box(-3,-16,5,2,0x7697dc)
for(let sign of [-1,1]){
if(sit>.01){let a=sign*(14+sit*16),b=base-5-sit*3-6*P(2.71,2.96,3.24)-beg*2
set(x+a,b,sign*(1+.1*sob),1);oval(0,0,7+sit*2,5+sit*5,ink);oval(0,0,5.5+sit*2,3.5+sit*5,dark);oval(1,-1,5.6+sit,3+sit*4,blue);oval(1,1,4.4,5*sit,sky);box(-2,-8,1,3,nav);box(2,-8,1,3,nav)}
}
let lift=K(0,0,1.56,0,1.78,12,2,10,2.14,8,2.36,12)
let py=y-20*u-lift,flip=A(2.39,3.29)
if(t>=2.36&&t<3.62){let a=(t-2.36)/1.26;py=42+73*a-4*52*a*(1-a)}
let bowlY=y+21+2*beg+2*sob
if(t>3.38)py=mix(py,bowlY,A(3.38,3.62))
let size=1+.32*beg+.045*P(3.59,3.82,4.02)
let reach=K(0,0,.64,0,1.14,1,2.37,1,2.66,.8,3.04,.67,3.44,1)
let ax=K(0,33,.65,33,.91,41,1.14,24,2.37,24,2.81,37,3.17,32,3.6,23)+beg*7
let ay=mix(y+20,py,reach)
if(t>2.36&&t<3.58)ay=K(2.36,42,2.67,70,2.98,97,3.17,83,3.58,bowlY)
if(t<1.14)ay=K(0,y+20,.64,y+20,.91,y-1,1.14,py)
for(let sign of [-1,1]){
set(x,y,sign,1)
let bx=ax,by=ay-y
let midX=mix(max(31,(bx+29)/2),30,A(3.3,3.5))
let root=11-20*clamp((-by-8)/22);let midY=(by+root)*.5
stroke(ink,5,25,root,midX,midY,bx,by);stroke(dark,3.6,25,root,midX,midY,bx,by);stroke(blue,2.9,25,root-1,midX,midY-1,bx,by-1)
}
pot(x,py,size,flip,1-.23*beg)
for(let sign of [-1,1]){
set(x+sign*ax,ay,sign,1);oval(0,0,5,4.7,ink);oval(0,0,3.7,3.4,blue);box(-2,-2,3,1,sky)
}
if(cry>.3)for(let sign of [-1,1]){let a=(t*2.4+sign*.19)%1;set(x,y,sign,1);oval(15+a*4,11+a*a*9,1.7,2.3,0x539de1);oval(15+a*4,10+a*a*9,1,1.5,ice);box(15+a*4,9+a*a*9,1,1,0xffffff)}
for(let sign of [-1,1]){
let puff=P(2.93,3.09,3.51)
if(puff){set(84+sign*(39+(t-2.93)*38),138-(t-2.93)*16);oval(0,0,puff*6,puff*4,white);oval(5,-3,puff*3,puff*3,white)}
if(beg>.25){set(x,y,sign,1);stroke(0xe27742,1,40,10,40+6*beg,6);stroke(0xe27742,1,41,16,41+8*beg,16);stroke(0xe27742,1,40,22,40+6*beg,26)}
star(84+sign*33,py-6,5*P(2.39,2.78,3.2),0xffffff)
}

let zoom=3.02+.32*(first+second)+1.32*slam
let output=Buffer.alloc(320*320*3)
for(let row=0;row<320;row++)for(let col=0;col<320;col++){
let r=R(102+(row-185)/zoom),c=R(84+(col-160)/zoom),j=(row*320+col)*3
let src=(r*168+c)*3
output.writeUIntLE(buf.readUIntLE(src,3),j,3)
}
if(i>=11&&i<=42){
let n=i<20?1:i<31?2:3,sz=R(n==3?77+6*sin(i*2):59+10*(first+second))
let txt=fs.readFileSync('word'+n+'_'+sz+'.rgba')
let w=txt.length/4/100
for(let v=0;v<100;v++)for(let h=0;h<w;h++){
let a=(v*w+h)*4,d=((v+R(n===3?2:4))*320+160-Math.floor(w/2)+h)*3
if(txt[a+3]>120)output.writeUIntLE(txt.readUIntLE(a,3),d,3)
}
}
fs.writeSync(1,output)
}
for(let i=0;i<48;i++)frame(i)
