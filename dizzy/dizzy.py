from night import *
import night
from PIL import ImageFont
from functools import lru_cache
FONT=__import__('os').environ.get('FONT','/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc')
FPS=20;N=240
def bump(t,a,b,c,d):return ease((t-a)/(b-a))-ease((t-c)/(d-c))
def back(z):
 z=max(0,min(1,z));return 1+2.2*(z-1)**3+1.2*(z-1)**2
# ---- globe motion
def motion(t):
 lift=bump(t,1.55,2.05,4.35,4.8)
 A=bump(t,2.0,2.5,3.9,4.4);p=2*pi*2.5*(t-2)
 return 15*lift+A*25*sin(p), -17*lift-A*7*sin(2*p+.6), -5*lift+A*15*sin(p-.35)
# ---- snow: simulated once, driven by the real globe motion
def simulate():
 r=np.random.default_rng(12);n=300
 x=r.uniform(-50,50,n);y=r.uniform(40,46,n);vx=np.zeros(n);vy=np.zeros(n)
 fall=r.uniform(17,34,n);ph=r.uniform(0,6.28,n);out=[]
 sub=4;dt=1/FPS/sub
 for k in range(N):
  for j in range(sub):
   t=k/FPS+j*dt;h=.02
   a=[(motion(t+h)[i]-2*motion(t)[i]+motion(t-h)[i])/h/h for i in (0,1)]
   A=bump(t,2.0,2.5,3.9,4.4)
   vx+=(-a[0]*.055+A*900*np.sin(ph*3+y*.07+t*9))*dt-vx*2.4*dt
   vy+=(-a[1]*.05-A*r.uniform(0,900,n)*(y>5)+A*500*np.cos(ph*5+x*.08+t*8))*dt-(vy-fall)*2.4*dt
   x+=(vx+6*np.sin(ph+t*2))*dt;y+=vy*dt
   d=np.hypot(x,y);o=d>71
   x[o]*=71/d[o];y[o]*=71/d[o];vx[o]*=-.3;vy[o]*=.6
   g=y>45;y[g]=45;vy[g]=0;vx[g]*=.8
  out.append((x.copy(),y.copy()))
 return out
SNOW=simulate()
def flurry(k,front):
 x,y=SNOW[k]
 for i in range(len(x)):
  if (i%3==0)!=front or y[i]>=44.5:continue
  u,v=round(110+x[i]),round(110+y[i])
  if i%23==0:star(u,v,2,'ffd98a')
  else:rect(u,v,1+(i%7==0),1+(i%7==0),'fffde9' if front else 'c4f6ff')
S=122
def character(t):
 A=bump(t,2.0,2.5,3.9,4.4);p=2*pi*2.5*(t-2)
 # three spins that overshoot and settle
 z=max(0,min(1,(t-2.15)/3.1));turn=.3-6*pi*(1-(1-z)**2.1)
 woozy=bump(t,4.5,5.0,7.0,7.5)
 slip=max(0,min(1,(t-7.2)/.28));slip=slip*slip
 fix=ease((t-10.55)/.4)
 drop=slip*(1-fix)
 roll=A*.30*sin(p-1.2)+.42*ease((t-3.9)/.6)*(1-ease((t-7.2)/.3))+woozy*.07*sin(t*5)
 pitch=-.70*drop+A*.12*sin(p*2)
 hatlift=A*(5+5*sin(p*2))-7*drop+7*bump(t,10.5,10.7,10.85,11.0)
 mood=None
 if 2.6<t<7.42:mood=int(t*9)
 elif .85<t<1.0 or 11.25<t<11.4:mood='shut'
 im=fish(turn,roll,pitch,hatlift,mood).resize((S,S),Image.Resampling.LANCZOS)
 al=im.getchannel('A').point(lambda q:255 if q>127 else 0)
 im=im.convert('RGB').point(lambda q:min(255,round(q*1.13))).quantize(48,dither=0).convert('RGBA');im.putalpha(al)
 # squash and stretch from the feet
 breathe=.012*sin(2*pi*t/2)
 land=0
 for a,k in [(4.8,.10),(7.48,.13)]:
  if t>a:land+=k*math.exp(-(t-a)*5)*cos((t-a)*17)
 sy=1+breathe-land+A*.05*sin(p*2)
 w,h=round(S*(2-sy)),round(S*sy)
 im=im.resize((w,h),Image.Resampling.NEAREST)
 c=canvas(220,240);c.paste(im,(110-w//2,157-round(h*.945)),im)
 lean=A*13*sin(p+.9)+woozy*9*sin((t-4.5)*4.2)
 dx=A*-17*sin(p-.5)+woozy*7*sin((t-4.5)*4.2)
 dy=-A*13*abs(sin(p))
 return c.rotate(-lean,center=(110,155),translate=(round(dx),round(dy))),dx,lean
GLASS=Image.fromarray(((r<.95)*255).astype('uint8'))
def halo(im,t,dx,lean,front):
 c=canvas(220,240);use(c);stars(t,dx,lean,front)
 c.putalpha(ImageChops.multiply(c.getchannel('A'),GLASS));im.paste(c,mask=c);use(im)
def stars(t,dx,lean,front):
 k=bump(t,4.5,4.9,7.1,7.4)
 if k<.05:return
 for i in range(5):
  a=t*4.6+i*2*pi/5
  if (sin(a)>0)!=front:continue
  x=round(110+dx+lean*1.25+(26+20*k)*cos(a));y=round(58+12*k*sin(a)+2*sin(t*6+i))
  R=8 if front else 6
  def fat(rr,c):poly([(x+(rr if j%2==0 else rr*.45)*sin(j*pi/5),y-(rr if j%2==0 else rr*.45)*cos(j*pi/5)) for j in range(10)],c)
  fat(R+1.6,'3a1626');fat(R,['ffd23f','fff0a0'][i%2])
def globe2(k):
 t=k/FPS;im=ball.copy();use(im)
 for i,(x,y) in enumerate([(85,60),(139,68),(65,103),(155,95),(111,44),(73,132)]):
  n=round(2+2*sin(pi*t/2+i*4));star(x,y,n,'ffcd68');star(x,y,n//2,'fffad0')
 flurry(k,False)
 f,dx,lean=character(t)
 halo(im,t,dx,lean,False)
 clip=Image.fromarray(((r<.965)*255).astype('uint8'))
 f.putalpha(ImageChops.multiply(f.getchannel('A'),clip));im.paste(f,mask=f)
 halo(im,t,dx,lean,True)
 flurry(k,True)
 im.paste(rim,mask=rim)
 return im
# ---- letter
def envelope(im,t):
 o=bump(t,7.75,8.15,10.75,11.1)
 if o<=.01:return
 use(im)
 poly([(262,271),(386,244),(440,300),(330,321)],'ce7842')
 poly([(262,271),(386,244),(368,286)],'5a1f2c')
 q=1-2*o;ax,ay=324+44*q,257+(29 if q>0 else 40)*q
 poly([(262,271),(ax,ay+3),(386,244)],'863334')
 poly([(262,271),(ax,ay),(386,244)],'ffb961' if q>0 else 'e08a48')
 line([(264,271),(385,244)],'ffde93',2)
 sx,sy=324+36*q,257+26*q
 for rr,c in [(11,'801829'),(9,'d93123'),(7,'97162b')]:ell(sx,sy,rr,max(2,(rr-2)*max(.35,abs(q))),c)
@lru_cache(1)
def card():
 im=canvas(132,104);use(im)
 rect(2,3,130,101,'2d1122');rect(0,0,130,101,'7d1a2b');rect(1,1,128,99,'fff3d6')
 rect(4,4,122,93,'c9283a');rect(5,5,120,91,'fff3d6')
 for x in range(8,122,6):rect(x,7,2,1,'2f7a5a');rect(x,93,2,1,'2f7a5a')
 def text(s,x,y,size,c):
  m=Image.new('L',(132,104));ImageDraw.Draw(m).text((x,y),s,255,ImageFont.truetype(FONT,size,index=3),anchor='mm')
  im.paste('#'+c,mask=m.point(lambda v:255 if v>120 else 0))
 text('聖誕快樂',66,32,26,'e8b0a0');text('聖誕快樂',65,31,26,'b81f33')
 f=fish(.3).resize((56,56),Image.Resampling.LANCZOS)
 f.putalpha(f.getchannel('A').point(lambda v:255 if v>127 else 0))
 im.paste(f,(9,42),f);use(im)
 text('鱼蛋 敬上',91,66,13,'2d4f86')
 for x,y in [(76,84),(91,82),(106,84)]:star(x,y,4,'e9a531')
 for x,y in [(113,12),(117,15),(113,17)]:ell(x,y,2,2,'d5283a')
 return im
def show_card(im,t):
 z=(t-8.05)/.6;q=ease((t-10.3)/.5)
 if z<=0 or q>=1:return
 k=max(.08,back(z)*(1-q));m=ease(z)*(1-q)
 c=card();c=c.resize((max(4,round(132*k)),max(4,round(104*k))),Image.Resampling.NEAREST)
 c=c.rotate(-5+1.5*sin((t-8)*2.6),Image.Resampling.NEAREST,expand=True)
 x=294+(281-294)*m;y=203+(92-203)*m+1.5*sin(t*3)*m
 im.paste(c,(round(x-c.width/2),round(y-c.height/2)),c)
 use(im)
 if .1<z<1.6:
  for i in range(12):
   a=i*pi/6;d=30+60*ease(z/1.6);star(round(x+d*1.25*cos(a)),round(y+d*sin(a)),max(1,round(4*(1-z/1.6)+1)),['ffd65c','fff3b0','ff7a5c'][i%3])
def render(k):
 t=k/FPS;mx,my,angle=motion(t)
 lift=max(0,-my/17);x=169+round(mx);y=142+round(my)
 im=hearth(t)
 shadow=radial(170+mx*.6,238,64+10*min(lift,1),10)
 im=Image.fromarray((np.asarray(im)*(1-shadow*(.94-.5*min(lift,1)))).clip(0,255).astype('uint8'))
 envelope(im,t);im.paste(fg,mask=fg)
 obj=canvas(540,410)
 def hold(b):
  for s in [-1,1]:
   d=1-ease((t-(.55 if s==-1 else .7))/.85)+ease((t-(4.95 if s==1 else 5.1))/.9)
   if d>=1:continue
   h=hands[s,b]
   u=270+s*round((64 if s==-1 else 75)+d*(130 if s==-1 else 229));v=165+round((74 if s==-1 else 31)+d*(99 if s==-1 else 159))
   obj.paste(h,(u-(32 if s==1 else 163),v-41),h)
 hold(0)
 f=globe2(k);obj.paste(f,(160,55),f.getchannel('A').point(lambda p:255 if p else 0))
 hold(1)
 if abs(angle)>.05:obj=obj.rotate(angle,center=(270,165))
 im.paste(obj,(x-270,y-165),obj)
 im=im.rotate(6).crop((40,40,400,280))
 show_card(im,t)
 return im
if __name__=='__main__':
 if sys.argv[1]=='all':
  from multiprocessing import Pool
  with Pool(int(__import__('os').environ.get('JOBS','3'))) as pool:
   for im in pool.imap(render,range(N),chunksize=3):sys.stdout.buffer.write(im.tobytes())
 else:
  ks=[int(float(v)*FPS) for v in sys.argv[1:]]
  o=Image.new('RGB',(3*480,320*((len(ks)+2)//3)))
  for i,k in enumerate(ks):o.paste(render(k).resize((480,320),0),(i%3*480,i//3*320))
  o.save('v.png')
