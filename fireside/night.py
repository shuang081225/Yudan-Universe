from fine import fish, rgb, np, Image, sin, cos, pi
from PIL import ImageDraw,ImageFilter,ImageChops
import random,math,sys
def use(im):
 global g
 g=ImageDraw.Draw(im)
def ell(x,y,a,b,c):g.ellipse((x-a,y-b,x+a,y+b),'#'+c)
def rect(x,y,w,h,c):g.rectangle((x,y,x+w-1,y+h-1),'#'+c)
def line(p,c,w=1):g.line(p,'#'+c,w,joint='curve')
def poly(p,c):g.polygon(p,'#'+c)
def star(x,y,r,c):
 poly([(x,y-r),(x+1,y-1),(x+r,y),(x+1,y+1),(x,y+r),(x-1,y+1),(x-1,y-1)],c)
def ease(z):return .5-.5*cos(pi*max(0,min(1,z)))
def mix(c,d,t):return bytes(np.clip(rgb(c)*(1-t)+rgb(d)*t,0,255).astype('uint8')).hex()
def canvas(w,h):return Image.new('RGBA',(w,h))
R=random.Random(28);ri=R.randint;pick=R.choice
W,H=440,320
Y,X=np.mgrid[:H,:W]
def radial(x,y,w,h):return np.exp(-((X-x)/w)**2-((Y-y)/h)**2)[...,None]
room=Image.new('RGB',(W,H),'#170f21');use(room)
for i in range(0,440,34):
 rect(i,0,31,250,'301525');rect(i,0,3,250,'622839')
for j in range(10):
 for i in range(7):
  x=190+i*47-j%2*23;y=40+j*21
  rect(x,y,44,18,pick(['5f2830','733039','452030','863833']))
  rect(x,y,44,2,'aa4834')
rect(201,92,215,169,'271120');ell(308,111,107,50,'271120')
rect(211,103,195,126,'110c19')
for y,h,c in [(26,25,'260f21'),(41,7,'9c3b29'),(48,9,'421728'),(56,4,'da6732')]:rect(131,y,309,h,c)
for x in (213,376):
 poly([(x,44),(x+24,42),(x+23,94),(x+6,106),(x-12,105),(x-17,94),(x,81)],'a01b2b')
 rect(x-4,42,32,14,'ffcf93');ell(x-10,96,9,9,'f49f65')
for i in range(230):
 x=ri(115,440);y=ri(8,32)+int(8*cos(x*.039))
 line([(x-8,y-9),(x+ri(-11,17),y+13)],pick(['142125','204134','14282b','366041']),6)
for i in range(120):
 x=ri(0,93);y=ri(0,207)
 ell(x,y,ri(6,30),ri(7,25),pick(['0d1e27','0f302e','15212c']))
bulbs=[]
for i in range(33):
 x=ri(0,88) if i<18 else ri(140,440);y=ri(10,217) if i<18 else ri(19,40)
 bulbs.append((x,y,ri(2,6),pick(['ff521c','ffad29','ffc452','fc4825'])))
for x,y,r,c in bulbs:ell(x,y,r+2,r+2,c);ell(x,y,r-1,r-1,'fff19e')
warm=radial(305,176,111,87)
wood=canvas(W,H);use(wood)
for y in range(221,H):
 rect(0,y,W,1,mix('9e4234','34182b',(y-221)/99))
for i in range(670):
 x=ri(-60,440);y=ri(221,H)
 line([(x,y),(x+ri(5,70),y+ri(-1,1))],pick(['481a29','622133','89392c','b55435','542032']))
for y in (221,243,277,313):
 line([(0,y+5),(440,y-5)],'321224',3);line([(0,y+3),(440,y-7)],'d96533')
for i in range(140):
 x=int(R.gauss(302,31));y=ri(221,285)
 rect(x,y,ri(2,26),1,pick(['ffc15b','ff8437','ff5a23']))
# folded letter with wax seal
poly([(259,275),(388,248),(443,309),(344,319)],'2d1122')
poly([(262,271),(386,244),(440,300),(330,321)],'ce7842')
poly([(262,271),(368,290),(386,244)],'863334')
poly([(262,271),(368,286),(386,244)],'ffb961')
line([(264,271),(385,244)],'ffde93',2)
for r,c in [(11,'801829'),(9,'d93123'),(7,'97162b')]:ell(360,283,r,r-2,c)
star(360,283,5,'f35624')
woodarr=np.asarray(wood)[:,:,:3].astype(float)
vignette=(.36+.7*radial(211,161,219,178)).clip(0,1)
def hearth(t):
 a=t*pi/6
 im=room.copy();use(im)
 for i in range(12):
  x=232+i*13;h=round((54+25*sin(i*7+a*2)+12*cos(3*a+i))*(1+.32*cos(i-5)))
  for d,c in [(1,'c32b14'),(.79,'ff6714'),(.54,'ffbc21'),(.33,'fff089')]:
   p=[]
   for s in [1,-1]:
    for j in (range(17) if s==1 else range(16,-1,-1)):
     f=j/16
     p.append((x+int(s*(1-f)*d*21+11*sin(f*5+i-a*2)*f+6*cos(i+3*a)*f),round(204-h*f*d)))
   poly(p,c)
 for i in range(24):
  y=(i*17-t*15)%90
  ell(238+(i*53)%136+round(6*sin(a*3+i)),round(186-y),1,2,'ffb436')
 for x,y,k in [(209,201,-14),(283,202,-19),(235,210,7),(331,204,-3)]:
  line([(x,y),(x+66,y+k)],'300f17',14);line([(x,y-7),(x+66,y+k-7)],'f44413',3)
 for x,y,r,c in bulbs:ell(x,y,r+int(1.6*sin(2*a+x)),r,'fff2a1')
 im=im.filter(ImageFilter.GaussianBlur(2.6))
 f=1+.09*sin(a*3)+.06*sin(a*5)
 arr=np.asarray(im)+warm*[124,47,7]*f
 arr[221:]=woodarr[221:]*.82+warm[221:]*[105,42,2]*f
 return Image.fromarray((arr*vignette).clip(0,255).astype('uint8'))
# foreground branches
fg=canvas(W,H);use(fg)
def branch(x,y,dx,dy):
 line([(x,y),(x+dx,y+dy)],'321421',4)
 for i in range(85):
  t=R.random();s=pick([-1,1]);k=R.uniform(.055,.23)*(1-.6*t)
  u=x+int(dx*t);v=y+int(dy*t)
  line([(u,v),(u+int(k*(dx-s*dy)),v+int(k*(dy+s*dx)))],pick(['09202a','104042','176058','1d4951','101c2a','327057']),pick([1,2]))
for p in [(5,291,81,-69),(12,313,111,-40),(20,312,126,-7),(8,260,67,-71),(439,259,-75,-34),(444,265,-107,-11),(448,287,-80,-19)]:branch(*p)
for x,y in [(378,245),(369,250),(384,254),(66,235),(59,242),(70,245),(102,285),(95,293)]:
 ell(x,y,6,6,'391329');ell(x,y-1,5,5,'ae1e31');ell(x-1,y-3,3,2,'eb4124');rect(x-2,y-4,2,2,'ffcb6b')
for x,y in [(67,282),(403,235)]:
 rect(x-4,y-24,9,8,'d48232')
 for i,c in enumerate(['38122a','790f2b','ae1629','db3323','ff572c']):ell(x+i,y-i*2,20-i*2,20-i*2,c)
 line([(x-15,y-2),(x-12,y-9),(x-7,y-13)],'ffc47c',2)
 star(x+8,y-9,4,'fff598')
G=220
V,U=np.mgrid[:240,:220];r=np.hypot(U-110,V-110)/78
ball=canvas(220,240);use(ball)
for j in range(78,0,-1):
 c=mix('376e88','101631',(j/78)**.52)
 ell(110,110,j,j,c+'ed')
for i in range(143):
 x=ri(36,183);y=ri(34,165)
 if r[y,x]<.92:rect(x,y,1,1,pick(['4d839e','769faa','e5dcbb']))
for x,y,h in [(55,150,39),(71,147,58),(151,150,44),(167,149,31)]:
 for j in range(3):
  w=int(h*(.12+j*.052));v=y-h+round(h*(.49+.25*j))
  for k,c in enumerate(['0f2339','1c495e','6197a5','c9e3d7']):
   poly([(x-w+k,v-k*2),(x,v-int(.47*h)),(x+w-k,v-k*2),(x,v+2-2*k)],c)
  rect(x-w+2,v-4,2,2,'ffcd68');rect(x+w-4,v-5,2,2,'ffa743')
 star(x,y-h,4,'ffe994')
for y,w,h,c in [(201,61,12,'130f23'),(199,62,12,'6b2630'),(197,62,12,'ec9540'),(195,62,12,'4e202d'),(192,59,12,'120e22')]:ell(110,y,w,h,c)
for i in range(-57,58):
 k=round(12*math.sqrt(1-(i/58)**2))
 rect(110+i,166+k,1,27,mix('1c4346','0e1123',abs(i/57)))
 for y,c in [(170,'ad5027'),(171,'ffd674'),(190,'963630'),(191,'ffb53c'),(193,'722331')]:rect(110+i,y+k,1,1,c)
for i in range(-7,8):
 x=110+round(56*sin(i*.21));y=181+round(12*cos(i*.21))
 star(x,y,2 if i%2 else 4,'ffc85a')
for y,w,h,c in [(167,63,12,'301024'),(165,63,12,'db7936'),(163,63,12,'ffe393'),(161,62,12,'773037'),(160,60,11,'391a2d'),(158,59,11,'83a3b5'),(156,58,11,'cde4e2'),(154,54,9,'fff8dc'),(155,36,5,'94b9c9')]:ell(110,y,w,h,c)
for x in (55,157):rect(x,166,8,2,'fff4ae')
# silk bow
for s in [-1,1]:
 def bow(p,c):poly([(104+s*x,186+y) for x,y in p],c)
 bow([(0,2),(10,4),(23,20),(15,18),(14,24)],'601329')
 bow([(1,3),(7,3),(20,18),(14,15),(13,20)],'ce2630')
 bow([(0,0),(15,-10),(20,-9),(23,6),(19,10),(5,6)],'551129')
 bow([(2,0),(15,-9),(19,-8),(21,5),(18,7),(4,4)],'ce212a')
 bow([(3,0),(14,-8),(18,-8),(19,-5)],'ff6636')
 bow([(4,1),(16,0),(18,4)],'85112b')
ell(104,186,6,6,'64152c');ell(104,185,5,5,'f64424');rect(102,181,4,2,'ffb65c')
rim=canvas(220,240);use(rim)
for start,end,w,c,rad in [(141,295,2,'99c7ce',78),(295,395,2,'ffa648',78),(194,249,2,'fff8dd',76),(257,288,1,'fff6c9',77),(313,377,1,'fff6ba',77),(147,174,2,'91edef',74),(201,228,4,'f2ffef',70),(231,236,3,'fff6cb',70),(314,342,2,'ffbb58',71),(356,383,3,'ff9034',73),(368,389,1,'ffdf87',67)]:
 g.arc((110-rad,110-rad,110+rad,110+rad),start,end,'#'+c,w)
for x,y in [(56,76),(153,51),(177,116),(72,51)]:star(x,y,4,'fffbe4')
flakes=[(ri(-72,72),R.uniform(0,3.3),R.uniform(20,36),ri(0,999),ri(0,13)) for _ in range(185)]
def snow(t,front):
 u=t-1.84
 if u<0:return
 for i,(x,b,s,q,z) in enumerate(flakes):
  if (i%3==0)!=front:continue
  v=u-b
  if i<70:
   if u<b*.27:continue
   v=u-b*.27
   y=round(155-115*sin(min(1,v/1.1)*pi/2)*(1-.004*(q%183))+max(0,v-1.1)*s)
  else:
   if v<0:continue
   y=round(35+v*s)
  x=round(110+x+sin(q+v*2)*(7+13*math.exp(-max(v,0))))
  if y>156 or r[y,x]>.946 or (front and 87<x<133 and 81<y<121):continue
  if z==13:star(x,y,2,'fffde6')
  else:rect(x,y,1+(z==12),1+(z==12),'fffde9' if front else 'c4f6ff')
 for i in range(12):
  if (i%2==0)!=front:continue
  v=u-i*.35-.24
  if v<0:continue
  p=None
  for j in range(21):
   a=v*3+i*7+j*.34
   x=round(110+(-1 if i%4<2 else 1)*(42+13*sin(i*2+v*1.5)+4*cos(a)))
   y=round(31+v*(21+i%4*2)+j*.91+sin(a))
   if y>155 or r[y,x]>.94:p=None;continue
   c=(['ff3852','a32650','ff8c60'] if i%3==1 else ['ffc349','d87729','fff694'])[int((a%6.28)/2.1)]
   if p:line([p,(x,y)],c,1+int(cos(a)>0))
   p=(x,y)
def globe(t):
 im=ball.copy();use(im)
 for i,(x,y) in enumerate([(85,60),(139,68),(65,103),(155,95),(111,44),(73,132)]):
  n=round(2+2*sin(pi*t/2+i*4));star(x,y,n,'ffcd68');star(x,y,n//2,'fffad0')
 snow(t,False)
 e=ease((t-2.1)/7.25)
 f=fish(-pi*2*e+.34).resize((104,104),Image.Resampling.LANCZOS)
 alpha=f.getchannel('A');f=f.convert('RGB').point(lambda v:min(255,round(v*1.13))).quantize(38,dither=0).convert('RGBA');f.putalpha(alpha)
 f.putalpha(f.getchannel('A').point(lambda p:255 if p>127 else 0))
 im.paste(f,(58,58-round(10*sin(e*pi))),f)
 snow(t,True)
 im.paste(rim,mask=rim)
 return im
def mitten(s,front):
 im=canvas(196,216);use(im)
 def p(coords,c):poly([(x+32,y+41) for x,y in coords],c)
 def l(coords,c,w=1):line([(x+32,y+41) for x,y in coords],c,w)
 def dot(x,y,r,c):ell(x+32,y+41,r,r,c)
 if not front:
  p([(0,-23),(12,-29),(28,-25),(43,-11),(49,17),(65,39),(146,120),(100,175),(14,69),(-15,24),(-18,-8)],'271526')
  p([(0,-21),(12,-27),(26,-23),(41,-10),(47,18),(62,42),(138,124),(99,170),(15,64),(-12,21),(-16,-8)],'811630')
  p([(4,-16),(12,-26),(26,-22),(39,-10),(43,19),(60,41),(30,56),(5,22)],'cc2429')
  l([(10,-26),(24,-22),(38,-10),(42,6)],'ff773c',3)
  for i in range(4):
   l([(20+i*6,-14+i*5),(21+i*6,-10+i*5)],'ec4430',2)
 else:
  # thumb, palm, cuff and sleeve
  p([(-14,23),(-24,10),(-26,0),(-22,-7),(-14,-10),(-7,-7),(6,6),(16,5),(35,0),(46,13),(52,32),(24,58),(4,47)],'321429')
  p([(-12,23),(-22,9),(-24,1),(-20,-6),(-13,-8),(-8,-5),(6,9),(26,5),(41,7),(51,29),(24,55),(6,45)],'851634')
  p([(-17,14),(-23,3),(-20,-6),(-13,-7),(-7,-3),(5,11),(24,6),(40,4),(49,23),(27,46),(7,38)],'d92330')
  p([(-19,8),(-21,1),(-17,-5),(-11,-5),(-8,-3),(2,9),(-3,17)],'fb4533')
  l([(-20,0),(-17,-5),(-12,-6),(-6,-1)],'ff9652',2)
  l([(9,8),(4,15),(-3,19)],'a51b31',2)
  l([(8,10),(20,7),(36,3),(43,8)],'ea3830',3)
  for i in range(4):
   for j in range(3):
    x=8+5*i+3*j;y=26+4*j-3*i
    l([(x-1,y-1),(x,y+1),(x+1,y-1)],'f34234')
  for i in range(8):
   a=pi*i/4;l([(25,20),(25+round(8*cos(a)),20+round(8*sin(a)))],'ffe3a0',2)
   dot(25+round(6*cos(a)),20+round(6*sin(a)),1,'ffe3a0')
  p([(16,55),(55,22),(162,84),(156,171),(78,164)],'201831')
  p([(21,54),(55,26),(162,90),(148,171),(84,155)],'254155')
  p([(39,48),(57,27),(161,91),(155,128)],'346065')
  l([(56,28),(157,90)],'db783c',3)
  for i in range(9):
   l([(28+i*5,60+i*6),(65+i*6,37+i*5)],'173048',3)
  for c,k,b in [('351731',2,11),('bb7761',1,10),('f6c184',0,9),('ffeac1',-3,7)]:
   for j in range(7):dot(18+6*j,51-4*j+k,b,c)
  for j in range(6):l([(17+j*6,50-j*4),(20+j*6,54-j*4)],'e7a679',2)
 return im if s==1 else im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
hands={(s,b):mitten(s,b) for s in [-1,1] for b in [0,1]}
def render(k):
 t=k/20
 lift=ease((t-1.52)/.64)-ease((t-4.25)/.86)
 amp=ease((t-1.84)/.54)*(1-ease((t-3.24)/.94))
 phase=(t-1.87)*pi*1.92
 angle=lift*(-6)+amp*14*sin(phase)
 x=169+round(14*lift+amp*12*sin(phase));y=142-round(14*lift+amp*6*sin(phase+.9))
 im=hearth(t);use(im)
 shadow=radial(170,238,64+14*lift,10+lift*4)
 arr=np.asarray(im)*(1-shadow*(.94-.58*lift))
 im=Image.fromarray(arr.astype('uint8'))
 im.paste(fg,mask=fg)
 obj=canvas(540,410)
 def hold(b):
  for s in [-1,1]:
   d=1-ease((t-(.39 if s==-1 else .59))/.96)+ease((t-(5.24 if s==1 else 5.48))/1.07)
   h=hands[s,b]
   u=270+s*round((64 if s==-1 else 75)+d*(130 if s==-1 else 229))
   v=165+round((74 if s==-1 else 31)+d*(99 if s==-1 else 159))
   obj.paste(h,(u-(32 if s==1 else 163),v-41),h)
 hold(0)
 f=globe(t);obj.paste(f,(160,55),f.getchannel('A').point(lambda p:255 if p else 0))
 hold(1)
 if angle:obj=obj.rotate(angle,center=(270,165))
 im.paste(obj,(x-270,y-165),obj)
 return im.rotate(6).crop((40,40,400,280))
if __name__=='__main__':
 if len(sys.argv)>1:
  from multiprocessing import Pool
  with Pool(int(__import__('os').environ.get('JOBS', '3'))) as pool:
   for im in pool.imap(render,range(240),chunksize=3):sys.stdout.buffer.write(im.tobytes())
 else:
  o=Image.new('RGB',(1080,480))
  for i,k in enumerate([0,32,53,65,85,170]):o.paste(render(k),(i%3*360,i//3*240))
  o.save('v.png')
