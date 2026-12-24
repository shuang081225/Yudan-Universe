from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,random,math,sys,os
W,H,N,FPS=320,180,240,20          # 12 s loop
L=480;BASE=140;FEET=165            # shop strip, shop floor, walking line
R=random.Random(11)
FD=os.environ.get('FONT_DIR','/usr/share/fonts/opentype/noto').rstrip('/')+'/'
def hx(c):return tuple(bytes.fromhex(c))
class P:                            # tiny pixel painter
 def __init__(s,w,h,bg=None):
  s.im=Image.new('RGBA',(w,h),hx(bg)+(255,) if bg else (0,0,0,0));s.d=ImageDraw.Draw(s.im)
 def r(s,x,y,w,h,c):s.d.rectangle((x,y,x+w-1,y+h-1),'#'+c)
 def l(s,p,c,w=1):s.d.line(p,'#'+c,w)
 def p(s,p,c):s.d.polygon(p,'#'+c)
 def e(s,x,y,a,b,c):s.d.ellipse((x-a,y-b,x+a,y+b),'#'+c)
 def t(s,x,y,txt,size,c,serif=False,th=115):
  f=ImageFont.truetype(FD+('NotoSerifCJK-Bold.ttc' if serif else 'NotoSansCJK-Black.ttc'),size,index=0)
  m=Image.new('L',s.im.size);ImageDraw.Draw(m).text((x,y),txt,255,font=f,anchor='mm')
  s.im.paste('#'+c,mask=m.point(lambda v:255 if v>th else 0))
# ------------------------------------------------------------ sky, Fuji
sky=P(W,H)
bands=['1d2350','262c60','343570','4a3f7e','654a88','85568c','a9648b','cc7787','e58f83','f3ab86','f9c593']
for y in range(120):
 z=y/120*(len(bands)-1);i=int(z);f=z-i
 for x in range(W):
  k=min(len(bands)-1,i+(f>[.2,.7,.45,.95][(x%2)+2*(y%2)]))
  sky.im.putpixel((x,y),hx(bands[k])+(255,))
def fuji(c,s):
 pk,b=[(150,46),(163,46)],112
 left=[(150-int(105*(j/12)**1.45),46+int((b-46)*j/12)) for j in range(13)]
 right=[(163+int(110*(j/12)**1.45),46+int((b-46)*j/12)) for j in range(13)]
 sky.p(left+right[::-1],c)
 sky.p([(150,46),(163,46),(171,56),(177,64),(171,62),(168,68),(162,60),(157,69),(151,61),(146,67),(142,62),(136,65),(143,55)],s)
 sky.p([(158,46),(163,46),(177,64),(171,62),(168,68),(163,58)],'d9b6cb')
fuji('57508c','fbe6e4')
for x in range(0,W):
 h=int(9+5*math.sin(x*.035)+3*math.sin(x*.09+1));sky.r(x,112-h,1,h+30,'463f78')
STARS=[(R.randrange(W),R.randrange(38),R.random()*6) for _ in range(26)]
sky.e(268,24,8,8,'fff0c4');sky.e(271,22,7,7,'262c60')
# ------------------------------------------------------------ roofs behind, period 240
mid=P(240,H);x=0
for w,h,k in [(38,40,0),(30,30,1),(44,46,2),(26,34,0),(40,38,1),(32,50,2),(30,33,0)]:
 y=BASE-h-22;c=['2c2b57','332f5e','292750'][k]
 mid.r(x,y+8,w,H-y,c);mid.p([(x-2,y+9),(x+w//2,y),(x+w+1,y+9)],'211f45');mid.l([(x,y+8),(x+w//2,y)],'e9dff0');mid.l([(x+w//2,y),(x+w,y+8)],'b9aed0')
 for i in range(3):
  u=x+5+i*(w-8)//3;v=y+13
  mid.r(u,v,5,6,R.choice(['ffcf74','ffb95c','1e1c40','ffe09a','1e1c40']));mid.r(u+2,v,1,6,c)
 if k==1:mid.l([(x+w-6,y+6),(x+w-6,y-9)],'1c1a3d');mid.l([(x+w-11,y-7),(x+w-1,y-7)],'1c1a3d');mid.l([(x+w-9,y-4),(x+w-3,y-4)],'1c1a3d')
 x+=w
mid.r(196,50,7,50,'3a3466');mid.r(196,50,2,50,'544a80');mid.r(195,49,9,3,'272450')      # bath-house chimney
# ------------------------------------------------------------ the street
S=P(L,H);s=S
OUT='1b1530'
def snowcap(x,y,w):
 for i in range(w):s.r(x+i,y-1-(1 if math.sin(i*.45+x)>-.2 else 0),1,2+(1 if math.sin(i*.45+x)>-.2 else 0),'f1eefb')
 for i in range(w):
  if math.sin(i*.8+x)>.55:s.r(x+i,y+1,1,1,'c9c6e6')
def tiles(x,y,w,h,c1,c2,over=5):
 s.p([(x+7,y),(x+w-7,y),(x+w+over,y+h),(x-over,y+h)],c1)
 for i in range(0,w+over*2,5):
  a=x-over+i;b=x+7+(w-14)*i/(w+over*2);s.l([(b,y),(a,y+h)],c2)
 s.r(x-over,y+h,w+over*2,2,OUT);s.r(x+6,y-2,w-12,3,c2);snowcap(x+6,y-2,w-12)
def wall(x,w,top,c,c2):
 s.r(x,top,w,BASE-top,c)
 for i in range(x,x+w,6):s.r(i,top,1,BASE-top,c2)
def window(x,y,w,h,glow='ffd98a',lo='ffb658',fr='3a2130'):
 s.r(x-1,y-1,w+2,h+2,fr);s.r(x,y,w,h,glow);s.r(x,y+h*2//3,w,h-h*2//3,lo)
 for i in range(x+w//4,x+w-1,max(4,w//4)):s.r(i,y,1,h,fr)
 s.r(x,y+h//2,w,1,fr)
def noren(x,y,w,h,c,c2,txt,tc,size):
 n=len(txt);s.r(x-2,y-2,w+4,2,'6b4a2f')
 for i in range(n):
  a=x+i*w//n;b=x+(i+1)*w//n
  s.r(a,y,b-a-1,h,c);s.r(a,y+h-2,b-a-1,2,c2);s.t((a+b)//2,y+h//2-1,txt[i],size,tc)
def flag(x,y,txt,c,tc):
 s.r(x-2,y-3,1,BASE-y+3,'8d8398');s.r(x-2,y-3,14,1,'8d8398');s.r(x,y-1,11,len(txt)*10+5,c)
 for i,ch in enumerate(txt):
  if ch=='ー':s.r(x+5,y+3+i*10,1,8,tc);s.r(x+4,y+3+i*10,1,2,tc)
  else:s.t(x+5,y+6+i*10,ch,10,tc)
# 1 ramen
wall(4,92,66,'6e3b33','5b2f2c');tiles(4,46,92,20,'3a3d63','2b2d50')
s.r(12,69,60,15,OUT);s.r(13,70,58,13,'f4dfb2');s.t(42,76,'らーめん',13,'b3212c')
window(10,96,36,30);s.r(12,112,32,1,'8a4a2f')
for i in range(3):s.e(17+i*11,109,3,3,'5b3140');s.r(14+i*11,112,7,9,['7a3f4a','4a5a86','6a5a3a'][i])       # customers
s.r(52,88,34,52,'3a2130');s.r(54,90,30,50,'ffcf7e');s.r(54,118,30,22,'f0a452');s.r(68,90,1,50,'3a2130')
noren(52,88,34,17,'c12a33','8f1b2a','ラーメン','fff3dd',9)
flag(90,84,'うまい','f0b429','8f1b2a')
# 2 wall, vending machines, tree, cat
s.r(106,110,50,30,'8f8aa8');s.r(106,108,50,3,'c2bdd6');snowcap(106,108,50)
for j in range(3):
 for i in range(5):s.r(106+i*11+(j%2)*5,113+j*9,1,8,'736e90')
 s.r(106,112+j*9,50,1,'736e90')
s.l([(143,110),(141,92),(135,82)],'4a3040',3);s.l([(141,92),(149,80)],'4a3040',2)
for a,b,q in [(132,78,9),(143,71,11),(152,79,8),(140,84,8)]:s.e(a,b,q,q-2,'35564f')
for a,b,q in [(131,75,7),(142,68,8),(152,76,6)]:s.e(a,b,q,q-3,'4c7a62')
for a,b in [(130,80),(138,74),(147,83),(153,78),(143,66)]:s.e(a,b,2,2,'f08a34');s.r(a-1,b-1,1,1,'ffd08a')
snowcap(135,62,16)
for i,(c,c2) in enumerate([('d8343f','a11f33'),('e9eef8','a9b3cf')]):
 a=107+i*18;s.r(a-1,100,18,41,OUT);s.r(a,101,16,39,c);s.r(a+13,101,3,39,c2);s.r(a+2,104,11,20,'fdfbe8')
 for j in range(3):
  for k in range(4):s.r(a+3+k*3-(k>2),105+j*6,2,4,['3aa36b','e2483f','f0b429','4a7fd0','8d5a3a'][(i+j*2+k)%5])
 s.r(a+3,128,8,5,OUT);s.r(a+12,117,1,3,'ffd23f');snowcap(a,100,16)
# 3 second-hand books
wall(162,72,72,'4f5a63','434d57');tiles(162,54,72,18,'574a63','433852')
s.r(168,73,50,17,OUT);s.r(169,74,48,15,'27463f');s.t(193,81,'古書店',14,'f6e3b0',False,135)
window(168,94,32,18)
for j in range(2):
 for i in range(14):s.r(168+i*2+i//4,95+j*9+(i*7%3),2,8-(i*7%3),R.choice(['b5443a','3f6f8a','d8a13c','5a8a5a','7a4f86','e8d8b0']))
s.r(164,118,40,22,'6d4a35');s.r(164,118,40,2,'94674a')
for j in range(2):
 for i in range(17):s.r(166+i*2+i//5,121+j*10+(i*5%3),2,8-(i*5%3),R.choice(['c4523f','44789a','e0b04a','68986a','86588f','f0e2be']))
 s.r(164,129+j*10,40,1,'4a3024')
s.r(208,94,20,46,'2a2030');s.r(209,95,18,45,'ffd48a');s.r(209,120,18,20,'c98a50');s.r(218,95,1,45,'2a2030')
# 4 public bath
wall(244,86,82,'e4d8c4','d2c3ae');s.r(244,118,86,22,'54607e')
for i in range(244,330,6):s.r(i,118,1,22,'454f6c')
s.r(244,128,86,1,'454f6c')
gab=[(238,82)]+[(238+i,int(82-34*math.exp(-((i-49)/27)**2)-3*math.cos((i-49)/49*3.14)*0)) for i in range(0,99,2)]+[(336,82)]
s.p(gab,'34466a')
for i in range(6,98,5):
 y=int(82-34*math.exp(-((i-49)/27)**2));s.r(238+i,y,1,82-y,'273656')
for i in range(0,99):
 y=int(82-34*math.exp(-((i-49)/27)**2));s.r(238+i,y-2,1,3,'f1eefb')
s.r(236,82,102,3,OUT);s.p([(272,82),(302,82),(287,66)],'e4d8c4');s.e(287,76,4,4,'c9a24a');s.e(287,76,2,2,'7a5a2a')
s.r(264,92,46,48,'4a2d2a');s.r(267,95,40,45,'ffe0a0');s.r(267,122,40,18,'f2b566');s.r(286,95,2,45,'4a2d2a')
s.r(265,93,44,1,'8a5a3a')
for i in range(3):
 a=266+i*14;s.r(a,94,13,20,'2f5fa8');s.r(a,112,13,2,'224a86')
s.t(287,103,'ゆ',19,'fff7e6',True)
window(249,96,10,14);window(315,96,10,14)
# 5 shrine corner
s.r(344,122,58,18,'7d7a98');s.r(344,120,58,3,'b4b0cc')
for i in range(5):s.r(344+i*12+3,124,1,16,'65618a')
for a,b,q in [(351,96,13),(372,86,17),(394,97,13),(362,104,14),(385,105,14)]:s.e(a,b,q,q-1,'20403f')
for a,b,q in [(350,92,9),(371,80,12),(394,92,9)]:s.e(a,b,q,q-3,'2f5d53')
snowcap(362,71,18);snowcap(344,86,11);snowcap(389,86,11)
for a in (353,389):s.r(a,88,5,52,'c4342f');s.r(a+3,88,2,52,'8f2030');s.r(a-1,134,7,6,'2a2038')
s.r(349,96,49,4,'c4342f');s.r(349,99,49,1,'8f2030');s.p([(343,80),(404,80),(401,88),(346,88)],'c4342f');s.p([(341,77),(406,77),(404,81),(343,81)],'2a2038');s.r(370,88,7,9,'f0c45a');s.r(372,90,3,5,'2a2038');snowcap(342,76,63)
for a in (362,370,378):s.p([(a,100),(a+4,103),(a+1,106),(a+4,110)],'fff7ee')
s.r(364,126,18,14,'a29fb8');s.r(367,122,12,4,'c0bdd4')
# 6 tobacco corner
wall(410,64,78,'8a5a48','784b3d');tiles(410,60,64,18,'2f5a58','234644')
s.r(414,81,56,13,OUT);s.r(415,82,54,11,'c9252f');s.t(442,87,'たばこ',12,'fff7ee')
for i in range(10):s.p([(412+i*6,95),(418+i*6,95),(417+i*6,103),(411+i*6,103)],'f7f0e2' if i%2 else 'd8474a')
window(416,106,28,16);s.r(414,124,32,16,'5d3a34');s.r(414,123,32,2,'b98a5a')
for i in range(9):s.r(417+i*3,118,2,4,['f4f0e0','c9252f','3f7f5a','e0b04a'][i%4])
s.e(430,112,4,4,'d9a98a');s.e(430,109,4,3,'cfcbd8');s.r(425,116,11,6,'6a5a86')                                # shopkeeper
s.r(450,106,18,34,'3a2130');s.r(451,107,16,33,'ffcf7e');s.r(451,126,16,14,'e59a50')
s.r(400,112,11,28,OUT);s.r(401,113,9,26,'d42f33');s.r(400,111,11,3,'e8474a');s.r(402,117,7,2,OUT);s.t(405,125,'〒',8,'fff7ee');snowcap(400,111,11)
# utility poles and wires, 240 apart
for a in (100,340):
 s.r(a,26,4,BASE-26,'4b4560');s.r(a,26,1,BASE-26,'6f688a');s.r(a-9,32,22,2,'3a3450');s.r(a-7,40,18,2,'3a3450')
 for k in (-8,-3,6,11):s.r(a+k,29,2,3,'cfcbe0')
 s.r(a+4,46,7,11,'5c5674');s.r(a+4,46,7,2,'f1eefb')
 for j in range(4):s.r(a,118+j*5,4,3,'f0b429' if j%2==0 else '2a2038')
for x in range(L):
 u=((x-102)%240)/240
 for y0,sg in ((31,13),(39,11)):s.im.putpixel((x,int(y0+sg*4*u*(1-u))),hx('231d3c')+(255,))
# ground
g=S
for y in range(BASE,H):
 c='6d678a' if y<147 else ('3f3a5c' if y>150 else '8d87a8')
 s.r(0,y,L,1,c)
s.r(0,BASE,L,1,'4b4668');s.r(0,150,L,1,'2b2744')
for x in range(0,L,16):s.r(x,141,1,6,'5a5578')
for i in range(190):
 x,y=R.randrange(L),R.randrange(151,H);s.r(x,y,R.randrange(1,5),1,R.choice(['4a4569','353053','524c72']))
for i in range(28):
 x=R.randrange(L);s.r(x,R.choice([148,149,150]),R.randrange(4,16),R.randrange(1,3),'e6e3f6')
for x in range(0,L,48):s.r(x,174,26,2,'c8c4dc')
# soft shop light and wet reflections
arr=np.asarray(S.im.convert('RGB')).astype(float);alpha=np.asarray(S.im)[:,:,3].copy()
up=arr[70:BASE][::-1];rr=np.zeros((H-151,L,3))
for i in range(H-151):
 row=up[min(len(up)-1,int(i*2.1))];rr[i]=np.roll(row,int(round(1.2*math.sin(i*1.7))),0)
lum=rr.max(2,keepdims=True);k=np.clip((lum-120)/135,0,1)*(.50*(1-np.arange(H-151)/50.))[:,None,None]
arr[151:H]=arr[151:H]*(1-k)+rr*k
STREET=Image.fromarray(np.dstack([arr.clip(0,255).astype('uint8'),alpha]),'RGBA')
STREET2=Image.new('RGBA',(L*2,H));STREET2.paste(STREET,(0,0));STREET2.paste(STREET,(L,0))
MID2=Image.new('RGBA',(720,H));[MID2.paste(mid.im,(i*240,0)) for i in range(3)]
# ------------------------------------------------------------ yudan, cut from the turnaround
src=np.asarray(Image.open(Path(__file__).resolve().parent.parent/'turnaround'/'left.png').convert('RGBA')).copy()
yy,xx=np.mgrid[:112,:96]
hatm=(yy<30)|((yy<37)&((xx<22)|(xx>70)))|((yy<36)&((xx<25)|(xx>65)))
tailm=(yy>=73)&((xx>71)|((yy>=90)&(xx>63)))
footm=(yy>=93)&(xx<48)&~((yy<95)&(xx>45))
def part(m):
 a=src.copy();a[~m]=0;return Image.fromarray(a)
HAT,TAIL,FOOT=part(hatm),part(tailm),part(footm)
bd=src.copy();bd[hatm|tailm|footm]=0
for y in range(26,30):bd[y,27:68]=src[30,27:68]
BODY=Image.fromarray(bd)
b2=BODY.copy();d=ImageDraw.Draw(b2)
d.rectangle((27,43,33,53),'#fdf1e0');d.line([(26,49),(28,51),(31,51),(33,49)],'#1a1440')
BLINK=b2
def tint(im,k):
 a=np.asarray(im).astype(float).copy();a[:,:,:3]*=k;return Image.fromarray(a.clip(0,255).astype('uint8'))
DARKFOOT=tint(FOOT,(.62,.62,.72))
def foot(ph):                       # one step: 8 frames planted, 8 frames swinging
 ph%=16
 if ph<8:return 8-2*ph,0            # moves back exactly as fast as the road
 z=(ph-8)/8;return round(-8+16*z),-round(5*math.sin(math.pi*z))
def yudan(k):
 im=Image.new('RGBA',(120,124))     # drawn facing left, mirrored at the end
 ph=k%16;bob=[0,1,1,0,-1,-2,-2,-1][ph%8];lag=[-1,0,1,1,0,-1,-2,-2][ph%8]
 ox,oy=12,10
 fx,fy=foot(ph+8);im.alpha_composite(DARKFOOT,(ox-fx+8,oy+fy-1))
 wag=[0,0,1,1,1,0,0,-1,-1,-1,-1,0,0,0,0,0][ph]
 im.alpha_composite(TAIL,(ox-1,oy-3+bob+wag))
 body=BLINK if k%80 in(50,51,52) or k%240 in(56,57,58) else BODY
 im.alpha_composite(body,(ox,oy-3+bob))
 im.alpha_composite(HAT,(ox,oy-3+lag))
 fx,fy=foot(ph);im.alpha_composite(FOOT,(ox-fx+3,oy+fy))
 return tint(im.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(.93,.90,1.0)),bob
FLAKES=[(R.randrange(W+40),R.randrange(H),R.choice([1,1,2]),R.random()*6.28,R.choice([1,2,2,3])) for _ in range(46)]
BOWL=P(34,30)
q=BOWL;q.e(16,12,15,11,'2a2038');q.e(16,12,14,10,'fffaf0');q.e(8,24,3,2,'2a2038');q.e(8,24,2,1,'fffaf0');q.e(4,28,1,1,'fffaf0')
q.p([(7,12),(25,12),(22,19),(10,19)],'c9252f');q.r(6,11,21,2,'7d1826');q.r(8,10,17,2,'f3c45e');q.r(9,9,5,2,'fff3cf');q.r(11,9,2,1,'f08a34');q.r(17,8,4,3,'f7f0f4');q.r(18,9,2,1,'ea6a8c');q.r(22,6,2,5,'2f5d4a')
def frame(k):
 t=k/FPS;im=sky.im.copy();d=ImageDraw.Draw(im)
 for x,y,p in STARS:
  if math.sin(2*math.pi*t/4+p)>-.3:d.point((x,y),'#fff3d6')
 o=k%240;im.alpha_composite(MID2.crop((o,0,o+W,H)))
 o=(k*2)%L;im.alpha_composite(STREET2.crop((o,0,o+W,H)));d=ImageDraw.Draw(im)
 def at(x):                         # street x -> screen x
  v=(x-o)%L;return v if v<W+30 else v-L
 # paper lanterns
 for i,(x,y,c,c2) in enumerate([(48,90,'e8413a','ff9a5c'),(89-2,72,'e8413a','ff9a5c'),(259,97-8,'fff0c8','ffd27a'),(313,89,'fff0c8','ffd27a'),(446,97,'e8413a','ff9a5c')]):
  v=at(x)+round(1.2*math.sin(2*math.pi*t/3+i));g=(math.sin(2*math.pi*t*1.5+i*2)>-.6)
  d.line([(at(x),y-4),(v,y)],'#2a2038');d.ellipse((v-4,y,v+4,y+11),'#'+OUT);d.ellipse((v-3,y+1,v+3,y+10),'#'+c);d.rectangle((v-1,y+2,v+1,y+9),'#'+(c2 if g else c));d.rectangle((v-2,y,v+2,y),'#2a2038')
 # steam from the ramen kitchen
 for i in range(7):
  a=(t/2+i/7)%1;x=at(30)+round(5*math.sin(a*7+i));y=round(92-34*a);r=1+round(3*a)
  if a<.85:d.ellipse((x-r,y-r,x+r,y+r),'#'+('f3e3ea' if a<.4 else 'b9a7c6'))
 # cat on the wall
 x=at(150);y=108;c='#f3a65a';tl=round(2*math.sin(2*math.pi*t/2))
 d.line([(x+6,y-1),(x+10,y+2),(x+10+tl,y+8)],fill='#c9793a',width=2)
 d.ellipse((x-5,y-9,x+7,y),c);d.ellipse((x-9,y-13,x-1,y-5),c);d.polygon([(x-9,y-10),(x-8,y-16),(x-5,y-12)],c);d.polygon([(x-5,y-12),(x-2,y-16),(x-1,y-10)],c);d.rectangle((x-2,y-8,x+4,y-8),'#c9793a');d.rectangle((x-1,y-5,x+5,y-5),'#c9793a')
 if k%60 not in(20,21,22):d.point((x-7,y-9),'#1b1530');d.point((x-3,y-9),'#1b1530')
 d.point((x-5,y-8),'#fff3e0')
 # far snow
 for i,(fx,fy,sz,p,v) in enumerate(FLAKES):
  if i%3==0:continue
  x=(fx-k*2*(W+40)/240*1+4*math.sin(2*math.pi*t/4+p))%(W+40)-20;y=(fy+k*v*H/240)%H
  d.point((round(x),round(y)),'#e9e4fa')
 # yudan with a contact shadow
 f,bob=yudan(k);X=88;d.ellipse((X+30,FEET-3,X+88,FEET+3),'#262142')
 im.alpha_composite(f,(X,FEET-109));d=ImageDraw.Draw(im)
 # hungry thought beside the ramen shop
 a=at(48)-(X+60)
 if -46<a<62:
  h=min(1,(62-a)/10,(a+46)/10);b=BOWL.im
  if h<1:b=b.resize((max(2,round(34*h)),max(2,round(30*h))),0)
  im.alpha_composite(b,(X+97,round(FEET-98+30-b.height+math.sin(t*4))))
 # near snow
 for i,(fx,fy,sz,p,v) in enumerate(FLAKES):
  if i%3:continue
  x=(fx-k*3*(W+40)/240+6*math.sin(2*math.pi*t/4+p))%(W+40)-20;y=(fy+k*(v+1)*H/240)%H
  d.rectangle((round(x),round(y),round(x)+1,round(y)+1),'#ffffff')
 return im.convert('RGB')
if __name__=='__main__':
 if sys.argv[1]=='all':
  for k in range(N):sys.stdout.buffer.write(frame(k).tobytes())
 elif sys.argv[1]=='strip':STREET.convert('RGB').resize((L*3,H*3),0).save('v.png')
 else:
  ks=[int(v) for v in sys.argv[1:]];o=Image.new('RGB',(3*W*2,H*2*((len(ks)+2)//3)))
  for i,k in enumerate(ks):o.paste(frame(k).resize((W*2,H*2),0),(i%3*W*2,i//3*H*2))
  o.save('v.png')
