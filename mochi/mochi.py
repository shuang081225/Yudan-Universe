from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np,math,random,sys
W,H,FPS,N=180,176,20,160
TABLE=152
R=random.Random(4)
def hx(c):return tuple(bytes.fromhex(c))
def cl(z):return max(0,min(1,z))
def ease(z):return .5-.5*math.cos(math.pi*cl(z))
# ------------------------------------------------ room
bg=Image.new('RGB',(W,H),'#5b3a4a');d=ImageDraw.Draw(bg)
def r(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),'#'+c)
for x in range(0,W,12):r(x,0,11,H,'664252');r(x,0,1,H,'553545')
r(0,100,W,3,'7c5160');r(0,103,W,50,'4b2f40')
for x in range(0,W,18):r(x,104,1,48,'3f2737')
r(8,12,66,64,'2d1c2c');r(10,14,62,60,'a86f55');r(13,17,56,54,'1d2a55')
for y in range(17,71):
 c=['1c2852','223262','2c3e72','3a4f86'][min(3,(y-17)//14)];r(13,y,56,1,c)
d.ellipse((50,22,60,32),'#fff1c8')
d.polygon([(13,71),(13,60),(26,54),(40,61),(54,56),(69,62),(69,71)],'#dfe4f6');d.polygon([(20,57),(26,44),(32,57)],'#2c4f57');d.polygon([(56,60),(62,46),(68,60)],'#2c4f57')
r(40,17,2,54,'a86f55');r(13,43,56,2,'a86f55');r(6,74,70,4,'c58a66')
for i in range(30):r(8+i*2,11,1,1,'c58a66')
r(110,44,62,4,'a86f55');r(110,48,62,1,'2d1c2c')
for x,h,c in [(113,20,'b5443a'),(119,24,'3f7f8a'),(125,18,'d8a13c'),(130,22,'6a5a96'),(136,19,'5a8a5a')]:r(x,44-h,5,h,c);r(x+1,44-h+3,3,1,'f3e2b8')
r(148,34,14,10,'d9d3c4');r(150,31,10,3,'5a8a5a')
for a,b in [(150,24),(155,20),(160,25),(153,28),(158,29)]:d.ellipse((a-4,b-4,a+3,b+3),'#4f8a5f')
BULB=[(x,round(5+5*math.sin((x%36)/36*math.pi)),['ffce5c','ff7f5c','8fd6c0','ffe9a8'][i%4]) for i,x in enumerate(range(4,W,12))]
for x in range(W):bg.putpixel((x,round(3+5*math.sin((x%36)/36*math.pi))),hx('34202f'))
r(0,TABLE-8,W,H,'b9764c')
for y in range(TABLE-8,H):
 r(0,y,W,1,'c98556' if y<TABLE-6 else ['b4714a','ad6a46','a56342'][min(2,(y-TABLE+6)//10)])
for i in range(46):r(R.randrange(W),R.randrange(TABLE-4,H),R.randrange(5,28),1,R.choice(['9a5a3e','bf7e55','a56444']))
def bowl():
 d.ellipse((139,155,175,163),'#7c452f');d.ellipse((143,137,171,150),'#fffdf4');d.ellipse((149,134,165,146),'#fffdf4')
 for a,b in [(150,139),(157,137),(162,141),(153,142),(167,143)]:r(a,b,2,1,'dcd9d2')
 d.pieslice((140,130,174,164),0,180,'#2c4f86');r(140,146,35,2,'e9eef8');r(151,162,13,2,'1e3866');d.ellipse((155,135,159,139),'#d8433f')
bowl()
# ------------------------------------------------ yudan
src=np.asarray(Image.open(Path(__file__).resolve().parent.parent/'turnaround'/'front.png').convert('RGBA')).copy()
yy,xx=np.mgrid[:112,:96]
hatm=(yy<30)|((yy<38)&((xx<24)|(xx>72)))|((yy<36)&((xx<27)|(xx>69)))
feet=yy>=93
HATA=src.copy();HATA[~hatm]=0;HAT=Image.fromarray(HATA)
BASE=src.copy();BASE[hatm|feet]=0
for y in range(26,30):BASE[y,30:66]=src[31,30:66]
FEET=src.copy();FEET[~feet]=0
SK=(252,241,224,255);INK=(16,20,62,255);PINK=(255,155,153,255)
def face(mood,pull=0,flush=0):
 im=Image.fromarray(BASE.copy());q=ImageDraw.Draw(im)
 if flush:
  for x in (36,60):q.ellipse((x-3,53,x+3,56),PINK)
  if flush>1:
   for x in (36,60):q.ellipse((x-4,52,x+4,57),(255,128,132,255));q.point((x-1,53),(255,205,200,255))
 def eyes():
  q.rectangle((35,43,42,51),SK);q.rectangle((54,43,61,51),SK)
 def two(p,w=1):
  q.line(p,INK,w);q.line([(96-x,y) for x,y in p],INK,w)
 if mood=='squint':eyes();two([(36,45),(41,48),(36,51)]);two([(36,46),(40,48),(36,50)])
 if mood=='shut':eyes();two([(36,48),(38,50),(40,50),(42,48)])
 if mood=='happy':eyes();two([(36,50),(38,47),(40,47),(42,50)]);two([(36,49),(38,46),(40,46),(42,49)])
 if mood=='grump':q.rectangle((35,42,42,46),SK);q.rectangle((54,42,61,46),SK);two([(35,45),(43,47)],2)
 if mood in('squint','grump','happy','squish'):q.rectangle((46,53,50,55),SK)
 if mood=='squish':
  eyes();two([(36,48),(42,48)]);two([(36,47),(42,47)]);q.ellipse((46,55,50,59),INK);q.ellipse((47,56,49,58),(214,84,92,255))
 if mood=='squint':
  w=3+round(pull*.35);q.polygon([(48-w,56),(48+w,56),(48+w-1,58),(48+w//2,60),(48-w//2,60),(49-w,58)],INK);q.polygon([(50-w,57),(46+w,57),(48+w//2-1,59),(49-w//2,59)],(214,84,92,255));q.line([(49-w//2,59),(47+w//2,59)],(255,160,160,255))
 if mood=='grump':q.line([(46,57),(47,56),(49,56),(50,57)],INK)
 if mood=='happy':q.line([(45,54),(47,56),(49,56),(51,54)],INK)
 return im
def dots(im,x,y,rows,cols):
 q=ImageDraw.Draw(im)
 for j,l in enumerate(rows):
  for i,c in enumerate(l):
   if c in cols:q.point((x+i,y+j),'#'+cols[c])
HEART=[" ooo ooo ","orrrorrro","orwrrrrro","orrrrrrro"," orrrrro ","  orrro  ","   oro   ","    o    "]
ANGRY=["  oro oro  ","  oro oro  ","ooro   oroo","rrro   orrr","oooo   oooo","           ","oooo   oooo","rrro   orrr","ooro   oroo","  oro oro  ","  oro oro  "]
SNOW=[(R.randrange(13,69),R.randrange(17,71),R.choice([1,2]),R.random()*6) for _ in range(20)]
# ------------------------------------------------ stretch and squash, 8 s loop
def lerp(keys,t):
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if a<=t<=b:return x+(y-x)*ease((t-a)/(b-a))
 return keys[-1][1]
def ring(t,a,amp,f,dec):return amp*math.exp(-(t-a)*dec)*math.sin((t-a)*f) if t>=a else 0
def shape(t):
 # len_: height of the body, wide: its width, both 1 at rest
 l=lerp([(0,1),(.55,1),(.8,.9),(1.55,1.62),(2.7,1.68),(2.84,.80),(3.05,1.04),(3.5,1.0),(4.05,.50),(5.2,.46),(5.36,1.34),(5.75,1.02),(5.92,.72),(6.12,1.06),(6.4,1),(8,1)],t)
 l+=ring(t,1.55,.035,16,1.4)*(t<2.7)+ring(t,2.84,-.10,19,4)*(t<3.5)+ring(t,4.05,.05,20,2.6)*(t<5.2)+ring(t,6.0,-.09,20,3.6)
 if t<.55 or t>7.3:l+=.012*math.sin(2*math.pi*t/2)
 w=1/l**.80 if l>=1 else 1/l**.62
 y=0
 if 5.3<t<5.92:z=(t-5.3)/.62;y=34*4*z*(1-z)
 return l,w,y
# how much each source row takes part in the change (hat, face, belly)
row=np.arange(8,95)
BV=np.where(row<30,.45,np.where(row<57,.38,2.0)).astype(float)
BV=np.convolve(np.pad(BV,4,mode='edge'),np.ones(9)/9,'valid')
BW=np.interp(row,[8,30,36,57,72,94],[.55,.62,.62,.85,1.0,1.0])
def solve(l):
 tgt=len(row)*l
 if l>=1:v=1+(BV/BV.mean())*(l-1)
 else:v=1+(np.interp(row,[8,30,57,94],[1.25,.55,.75,1.35]))*(l-1);v*=tgt/v.sum()
 return np.maximum(v,.12)
def mold(im,l,w,lean):
 a=np.asarray(im);v=solve(l);edge=np.concatenate([[0],np.cumsum(v)]);h=int(round(edge[-1]))
 out=np.zeros((h,220,4),'uint8');xs=np.arange(220)-110
 for j in range(h):
  i=min(len(row)-1,int(np.searchsorted(edge,j+.5)-1));k=1+(w-1)*BW[i]
  up=1-j/max(1,h-1);off=lean*math.sin(up*1.9)*up
  sx=np.round(48.5+(xs-off)/k-.5).astype(int);ok=(sx>=0)&(sx<96)
  out[j,ok]=a[row[i],sx[ok]]
 return Image.fromarray(out)
PUFF=[(R.uniform(-1,1),R.uniform(.5,1),R.choice([1,2,2,3])) for _ in range(12)]
def frame(k):
 t=k/FPS;l,w,y=shape(t);im=bg.copy();q=ImageDraw.Draw(im)
 for x,yy_,v,p in SNOW:q.point((13+(x-13+round(2*math.sin(2*math.pi*t/4+p)))%56,17+int(yy_-17+k*v*54/N*2)%54),'#ffffff')
 q.rectangle((40,17,41,70),'#a86f55');q.rectangle((13,43,68,44),'#a86f55')
 for i,(x,yb,c) in enumerate(BULB):
  on=math.sin(2*math.pi*t/1.6+i*1.3)>-.35;q.ellipse((x-2,yb-1,x+1,yb+3),'#'+(c if on else '8a5a58'))
  if on:q.point((x-1,yb),'#ffffff')
 for i in range(5):
  a=(t/4+i/5)%1;x=round(157+4*math.sin(a*8+i));z=round(133-24*a)
  if a<.8:q.ellipse((x-1,z-1,x+1+(a>.4),z+1),'#'+('d9b9b6' if a<.4 else '8f6672'))
 cx=84;sw=round((33*(1+(w-1)*.95))*(1-y/90));q.ellipse((cx-sw,TABLE-4,cx+sw,TABLE+4),'#7c452f')
 im=im.convert('RGBA')
 mood='open';pull=0
 if .2<t<.32 or .62<t<.9 or 3.2<t<3.32:mood='shut'
 if 1.75<t<2.7:mood='squish'
 if 2.7<=t<3.1 or 3.7<t<5.32:mood='squint';pull=6 if t>3.7 else 2
 if 6.05<t<7.1:mood='grump'
 if 7.1<=t<7.7:mood='happy'
 fl=2 if 3.8<t<7.6 else (1 if 1.6<t<=3.8 else 0)
 full=face(mood,pull,fl);full.alpha_composite(HAT)
 lean=(9*math.sin((t-1.55)*5.2)*cl((t-1.55)*2)*(1-ease((t-2.55)/.15)) if 1.55<t<2.7 else 0)
 b=mold(full,l,w,lean);base=TABLE-5-round(y)
 for lo,hi,s in ((20,48,-1),(48,84,1)):
  a=FEET.copy();a[:,:lo]=0;a[:,hi:]=0
  dx=round(s*12*(w-1)*1.0);dn=round(min(3,y*.12));im.alpha_composite(Image.fromarray(a),(cx-48+dx,base-94+(0 if y<1 else -1)))
 top=base-b.height+1
 if top<0:b=b.crop((0,-top,220,b.height));top=0
 layer=Image.new('RGBA',(W+240,H));layer.paste(b,(cx-110+120,top));im.alpha_composite(layer.crop((120,0,120+W,H)))
 q=ImageDraw.Draw(im)
 # little motion marks: pulled up, pressed down
 if 1.0<t<1.6:
  for x in (-36,36):
   z=round(10*((t*3)%1));q.line([(cx+x,96-z),(cx+x,86-z)],'#fff6cb');q.line([(cx+x-3,89-z),(cx+x,86-z),(cx+x+3,89-z)],'#fff6cb')
 if 3.55<t<4.05:
  for x in (-26,0,26):
   z=round(9*((t*4)%1));q.line([(cx+x,28+z),(cx+x,40+z)],'#fff6cb');q.line([(cx+x-3,37+z),(cx+x,40+z),(cx+x+3,37+z)],'#fff6cb')
 for a in (2.80,4.0,5.90):
  z=(t-a)/.45
  if 0<=z<1:
   for u,v,rr in PUFF:
    x=cx+(1 if u>0 else -1)*(34+abs(u)*14+26*ease(z));yq=TABLE-1-v*10*z;rq=rr*(1-z)+.6;q.ellipse((x-rq,yq-rq,x+rq,yq+rq),'#f1dcc4')
 if 6.15<t<7.05:dots(im,cx+22+(k//3)%2,62,ANGRY,{'o':'7d1826','r':'f2444a'})
 if 7.15<t<7.95:
  z=(t-7.15)/.8;dots(im,cx+32+round(2*math.sin(z*7)),86-round(16*z),HEART,{'o':'7d1826','r':'f2506a','w':'ffd9dd'})
 return im.convert('RGB')
if __name__=='__main__':
 if sys.argv[1]=='all':
  for k in range(N):sys.stdout.buffer.write(frame(k).tobytes())
 else:
  ks=[int(float(v)*FPS) for v in sys.argv[1:]];o=Image.new('RGB',(4*W*3,H*3*((len(ks)+3)//4)))
  for i,k in enumerate(ks):o.paste(frame(k).resize((W*3,H*3),0),(i%4*W*3,i//4*H*3))
  o.save('v.png')
