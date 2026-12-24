// 鱼蛋 · 数据之梦。输出 640 × 360 的 RGB24 帧，30 fps，8 秒循环。
const fs = require('fs')
const W=640, H=360, L=W*H*3, arr=new Float32Array(L), out=Buffer.alloc(L)
const {cos,sin,exp,floor,round:R,min,max,abs,pow,PI}=Math, TAU=PI*2
// 固定随机种子，确保同一帧总是出现相同的光点。
let seed=84
const rnd=()=>((seed=seed*16807%2147483647)/2147483647)
const dots=Array.from({length:900},()=>[rnd(),rnd(),rnd(),rnd(),rnd()])
const base=new Float32Array(L)
for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i+=3){
  let v=exp(-(((x-317)/224)**2+((y-177)/154)**2))
  let a=exp(-(((x-220)/230)**2+((y-252)/65)**2))
  let b=exp(-(((x-461)/252)**2+((y-92)/97)**2))
  base[i]=2+3*v+5*a
  base[i+1]=6+41*v+15*a+14*b
  base[i+2]=26+86*v+33*a+40*b
}

function light(x,y,q,r=.16,g=.69,b=1){
  if(x<0||x>=W||y<0||y>=H)return
  let i=(y*W+x)*3
  arr[i]+=q*r
  arr[i+1]+=q*g
  arr[i+2]+=q*b
}
function halo(x,y,w,h,p,r=.04,g=.5,b=1){
  for(let j=-h;j<=h;j++)for(let i=-w;i<=w;i++){
    let k=1-(j/h)**2-(i/w)**2
    if(k>0)light(x+i,y+j,p*k*k,r,g,b)
  }
}

const glyphs=['75557','26227']
function digit(x,y,z,q,s=1){
  for(let j=0;j<5*s;j++){
    let bits=+glyphs[z][floor(j/s)]
    for(let i=0;i<3*s;i++)if((4>>floor(i/s))&bits)light(x+i,y+j,q,.24,.78,1.12)
  }
}

function rain(t){
  for(let n=0;n<55;n++){
    let [u,v,d,j]=dots[n],x=R(n*12+6*u),s=n%13===0?2:1
    let y=R((v+t*(d>.8?2:1))%1*650)-15
    let q=(11+j*54)*(s===2?.6:1)
    for(let m=0;m<19;m++){
      let Y=y-m*8*s
      if(Y<0||Y>355)continue
      let a=q*(1-m/19)**1.7*(.86+.14*sin(2*TAU*t+m))
      if(m===0)halo(x+1,Y+2,7,14,a*.5)
      if(m%6!==5)digit(x,Y,((n*33321+7629)>>m)&1,a,s)
    }
  }
  for(let [u,v,d,j,g] of dots.slice(65,570)){
    let x=R(u*640+5*cos(TAU*t+g*10)),y=R((v+1-t)%1*380-8)
    let q=(25+115*d)*(.5+.5*cos(TAU*2*t+u*105))
    light(x,y,q)
    if(g>.89)halo(x,y,4,4,q*.55)
  }
}

// 0、1 两层置于角色后方，2 为前景。
function pathY(which,X,a){
  if(which===0)return 171-95*X+42*sin(X*6.2+.29*sin(a))+10*cos(a+X*9)
  if(which===1)return 218+35*cos(X*7+.4*sin(a))+X*57
  return 295+24*sin(X*7-1+.35*cos(a))-26*X+6*sin(a+X*9)
}
function stream(t,which){
  let front=which===2
  for(let x=0;x<W;x++){
    let a=t*TAU,X=x/W,y=pathY(which,X,a)
    let amp=front?.87:which===1?.95:.65
    let fade=front?.3+.7*min(1,abs(x-317)/160):1
    for(let k=0;k<13;k++){
      let mid=R(y+((k-6)*5)*sin(X*5.5+.6*sin(a)+which)+k*1.3+7*cos(a+k*.15+X*3))
      let v=(k===5||k===8?1:.27)*amp*fade
      let mod=(x+k*37+R(t*640*(k%2+1)))%128
      let bright=mod<32?(1-mod/32)**2:0
      let power=(27+bright*180)*v
      light(x,mid,power,.1,k%3===1?.45:.87,1.36)
      if(k===5||k===8){
        for(let j=-19;j<=19;j++)light(x,mid+j,(6+power*.24)*max(0,1-abs(j)/20)**3,.01,.52,1.65)
        if(mod===0){
          halo(x,mid,10,7,80*v)
          light(x,mid-1,132*v)
        }
      }
    }
  }
  for(let m=0;m<80;m++){
    let [u,v,d,j,g]=dots[600+m+which*86],x=R((u+2-t*(j>.66?2:1))%1*720)-40
    let y=R(pathY(which,x/W,TAU*t)+(v-.5)*82)
    let q=(35+130*g)*(front?min(1,abs(x-320)/150):.73)
    if(m%4===0){
      for(let l=0;l<5;l++)digit(x+l*5,y,((m*93+21)>>l)&1,q*.81)
    }else{
      for(let l=0;l<d*23;l++)light(x+l,y,q*(1-l/24))
      halo(x,y,7,4,.47*q)
      light(x,y+1,q)
    }
  }
}

const img=fs.readFileSync('nap.src')
if(img.length!==460*460*4)throw Error('Expected 460 × 460 RGBA sprite')
// 每轮漂浮呼吸两次，分别控制胸口、尾鳍和帽檐。
function character(t){
  let a=TAU*t,breath=sin(2*a-.5),ang=.046*sin(a-.65)
  let X=324+5*cos(a),Y=166+9*sin(a),c=cos(ang),s=sin(ang)
  for(let y=14;y<317;y++)for(let x=172;x<468;x++){
    let U=((x-X)*c+(y-Y)*s)/.56,V=((y-Y)*c-(x-X)*s)/.56
    let chest=exp(-((U+17)**2/14800+(V-78)**2/4300))
    let fluke=exp(-((U+77)**2/3500+(V-118)**2/1900))
    let brim=max(0,min(1,(-V-U*.29-30)/57))
    let u=R(224+U+chest*4*breath+fluke*6*sin(a-.9))
    let v=R(210+V-chest*6*breath+fluke*6*cos(a-.8)+brim*(2.7*sin(2*a-1)+U*.017*cos(a)))
    if(u<0||u>=460||v<0||v>=460)continue
    let k=4*(u+460*v),i=3*(x+W*y)
    if(img[k+3]<130)continue
    let r=img[k],g=img[k+1],b=img[k+2],rim=0
    for(let j of [k-8,k+8,k-3680,k+3680])if(img[j+3]<116)rim=.6
    arr[i]=r*.89+rim*26
    arr[i+1]=g*.96+rim*94
    arr[i+2]=b*.98+rim*159+14
  }
}
function render(n){
  let t=n/240
  arr.set(base)
  rain(t)
  stream(t,0)
  stream(t,1)
  halo(321,177,156,147,53,.02,.77,1.39)
  character(t)
  stream(t,2)
  for(let j=0;j<13;j++){
    let x=R(319+(122+18*sin(j*5))*cos(TAU*(j/13+t)))
    let y=R(174+(113+28*cos(j*19))*sin(TAU*(j/13+t)))
    let p=pow(max(0,sin(t*TAU*3+j*93)),5)
    if(abs(x-320)<99&&y>47&&y<286)continue
    halo(x,y,9,9,p*95)
    for(let i=-4;i<=4;i++){
      light(x,y+i,p*224*(1-abs(i)/5),.8,1,1)
      light(x+i,y,p*150*(1-abs(i)/4),.9,1,1)
    }
  }
  for(let i=0;i<L;i++)out[i]=min(255,R(arr[i]))
  fs.writeSync(1,out)
}
if(process.argv.length>2)for(let n of process.argv.slice(2))render(+n)
else for(let n=0;n<240;n++)render(n)
