from dizzy import *
FPS=20;T=14;N=FPS*T;K=.66
def clamp(z):return max(0,min(1,z))
# ------------------------------------------------ small globe
def shrink(im):
 im=im.resize((round(220*K),round(240*K)),Image.Resampling.LANCZOS);return im
gb=shrink(ball);gb.putalpha(gb.getchannel('A').point(lambda v:0 if v<90 else min(255,int(v*1.1))))
gr=shrink(rim);gr.putalpha(gr.getchannel('A').point(lambda v:0 if v<60 else min(255,int(v*1.5))))
C=round(110*K);RR=78*K;GW,GH=gb.size;FLOOR=round(33.5)
vv,uu=np.mgrid[:GH,:GW];inside=Image.fromarray(((np.hypot(uu-C,vv-C)<RR*.955)*255).astype('uint8'))
# ------------------------------------------------ octopus sprite
if not __import__('os').path.exists('octo.png'):sys.exit('缺少 octo.png，请看 README.md')
base=Image.open('octo.png').convert('RGBA');OW,OH=base.size
EY=[(18,22),(38,22)]     # eye centres, set from the source picture
swirl=["..#####..",".#.....#.","#..###..#","#.#...#.#","#.#.#.#.#","#.#..##.#","#..#....#",".#..####.","..#......"]
def octo(mood,q=0):
 im=base.copy();px=im.load();dk=(78,30,34,255)
 for y in range(22,27):
  for x in range(22,34):px[x,y]=px[28,21]
 if mood in('calm','shut'):
  for x,y in [(24,23),(25,24),(26,24),(27,24),(28,23),(29,24),(30,24),(31,24),(32,23)]:px[x,y]=dk
 if mood=='calm':return im
 for n,(cx,cy) in enumerate(EY):
  skin=px[cx+7,cy-1] if n==0 else px[cx-7,cy-1]
  for y in range(-5,6):
   for x in range(-5,6):
    if x*x+y*y<=27:px[cx+x,cy+y]=skin
  if mood=='shut':
   for x in range(-3,4):px[cx+x,cy+(1 if abs(x)<3 else 0)]=dk
  elif mood=='worry':
   for y in range(-4,5):
    for x in range(-4,5):
     if x*x+y*y<=17:px[cx+x,cy+y]=(255,246,232,255)
     if x*x+y*y<=4:px[cx+x,cy+y-1]=dk
  elif mood=='squeeze':
   for i in range(-3,4):
    x=(3-abs(i)*2+0) if n==0 else -(3-abs(i)*2)
    for e in (0,1):px[cx+x+(e if n==0 else -e),cy+i]=dk
  else:
   g=[list(l) for l in swirl]
   for _ in range(q%4):g=[list(l) for l in zip(*g[::-1])]
   for y in range(9):
    for x in range(9):
     if (x-4)**2+(y-4)**2<=22:px[cx+x-4,cy+y-4]=dk if g[y][x]=='#' else (255,246,232,255)
 if mood in('dizzy','squeeze','worry'):
  mx,my=28,24
  for y in range(-1,4):
   for x in range(-3,4):
    if x*x+(y-1)**2*2<9:px[mx+x,my+y+1]=(120,34,40,255) if y<2 else (240,128,118,255)
 return im
def jelly(im,amp,ph):
 if amp<.4:return im
 o=canvas(OW+12,OH)
 for y in range(OH):o.paste(im.crop((0,y,OW,y+1)),(6+round(amp*sin(ph+y*.16)*(y/OH)),y))
 return o
# ------------------------------------------------ globe motion
def move(t):
 lift=bump(t,2.75,3.1,6.0,6.35);A=bump(t,3.1,3.9,5.3,5.75)
 p=2*pi*(2.1*(t-3.1)+.12*max(0,t-3.1)**2)
 return 30*A*sin(p),-9*lift-A*6*sin(2*p+.6),A*17*sin(p-.35),A,p
def octopus(t):
 _,_,_,A,p=move(t);x=y=ang=0;sx=sy=1;mood='calm';j=0
 br=.02*sin(2*pi*t/2)
 sy+=br;sx-=br
 if .55<t<.7 or 13.55<t<13.7:mood='shut'
 if 1.75<t<3.25:mood='worry';j=.8 if t>2.3 else 0
 if 3.1<=t<5.72:
  z=clamp((t-3.75)/1.95);x=22*A*sin(p-1.1);y=-19*ease((t-3.6)/.5)+9*A*cos(p*.9)
  ang=-360*4*(z*z*(3-2*z));mood='worry' if t<3.75 else 'dizzy';j=2.2*A
  sx=1+.10*sin(p*2);sy=2-sx
 if 5.72<=t<7.7:        # splat on the front glass, then a slow slide down
  z=clamp((t-5.72)/.13);s=clamp((t-6.0)/1.7);s=s*s
  sx=1+.42*z*(1-.45*s);sy=1+.20*z*(1-s)+.25*s*(1-s);y=-24+20*s;x=2;mood='squeeze';ang=-9*z*(1-s);j=0
 if 7.7<=t<13.0:
  k=t-7.7;b=.22*math.exp(-k*5)*cos(k*17);sy=1-b;sx=1+b
  w=1-ease((t-12.2)/.7);x=4*w*sin(k*3.1);ang=6*w*sin(k*3.1+.5);mood='dizzy';j=2*w
 if 12.6<=t<13.05:x=3*sin(t*50);mood='squeeze';ang=0
 im=jelly(octo(mood,int(t*8)),j,t*9);w,h=max(4,round(im.width*sx*.98)),max(4,round(im.height*sy*.98))
 return im.resize((w,h),0),x,y,ang
# ------------------------------------------------ papers and books instead of snow
def sim():
 q=np.random.default_rng(5);n=74;kind=np.array([0]*17+[1]*5+[2]*52)
 x=q.uniform(-34,34,n);y=np.full(n,FLOOR+3.);vx=np.zeros(n);vy=np.zeros(n);an=q.uniform(-.5,.5,n)
 fall=np.where(kind==0,13,np.where(kind==1,46,q.uniform(12,24,n)));ph=q.uniform(0,6.28,n);out=[]
 for k in range(N):
  for s in range(4):
   t=(k+s/4)/FPS;dt=1/FPS/4;A=move(t)[3];p=move(t)[4]
   vx+=(A*1500*np.sin(ph*3+y*.09+t*10)+A*500*cos(p))*dt-vx*3*dt
   vy+=(-A*q.uniform(0,1300,n)*(y>8)+A*800*np.cos(ph*5+x*.1+t*9))*dt-(vy-fall)*3*dt
   x+=(vx+9*np.sin(ph+t*2.4)*(y<FLOOR+2)*(kind!=1))*dt;y+=vy*dt;an+=(vx*.05+vy*.02)*dt*(y<FLOOR+2)
   d=np.hypot(x,y);o=d>RR*.86;x[o]*=RR*.86/d[o];y[o]*=RR*.86/d[o];vx[o]*=-.3;vy[o]*=.5
   g=y>FLOOR+3;y[g]=FLOOR+3;vy[g]=0;vx[g]*=.8
  out.append((x.copy(),y.copy(),an.copy()))
 return kind,out
KIND,FLY=sim()
def quad(x,y,w,h,a,c):
 poly([(x+u*w*cos(a)-v*h*sin(a),y+u*w*sin(a)+v*h*cos(a)) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],c)
def litter(k,front):
 x,y,a=FLY[k]
 for i in range(len(x)):
  if (i%3==0)!=front:continue
  u,v=round(C+x[i]),round(C+y[i])
  if KIND[i]==2:
   if y[i]<FLOOR+2.5:rect(u,v,1,1,'fffde9')
  elif KIND[i]==0:
   if y[i]>FLOOR+2.5:quad(u,v,3.2,.7,0,'e9dcc0');continue
   quad(u,v,3.6,2.8*abs(cos(a[i]*2+k*.12))+.6,a[i],'5b5570');quad(u,v,2.8,2.2*abs(cos(a[i]*2+k*.12))+.3,a[i],'fff6df')
  else:
   c=['b53a3a','3d8f73','4a6fc4','c98a2c','7d4aa0'][i%5]
   if y[i]>FLOOR+2.5:quad(u,v-1,4.5,1.6,0,'2a1830');quad(u,v-1,3.5,.8,0,c);continue
   quad(u,v,4.6,3.6,a[i],'2a1830');quad(u,v,3.6,2.6,a[i],c);quad(u+1,v,.8,2.6,a[i],'ffeec0')
def fat(x,y,R,c):
 for rr,cc in [(R+1.4,'3a1626'),(R,c)]:poly([(x+(rr if j%2==0 else rr*.45)*sin(j*pi/5),y-(rr if j%2==0 else rr*.45)*cos(j*pi/5)) for j in range(10)],cc)
def globe3(k):
 t=k/FPS;im=gb.copy();use(im)
 litter(k,False)
 o,x,y,ang=octopus(t);l=canvas(GW,GH);use(l)
 q=bump(t,7.75,8.1,12.1,12.5)
 def ring(front):
  for i in range(4):
   a=t*4.4+i*pi/2
   if q>.05 and (sin(a)>0)==front:fat(round(C+x+(12+16*q)*cos(a)),round(C+FLOOR-46+6*sin(a)),5 if front else 4,['ffd23f','fff0a0'][i%2])
 ring(False)
 tmp=canvas(GW,GH);tmp.paste(o,(C-o.width//2,C+FLOOR-o.height+2),o)
 tmp=tmp.rotate(ang,Image.Resampling.NEAREST,center=(C,C+FLOOR-o.height/2),translate=(round(x),round(y)))
 l.alpha_composite(tmp);use(l);ring(True)
 l.putalpha(ImageChops.multiply(l.getchannel('A'),inside));im.paste(l,mask=l);use(im)
 litter(k,True)
 im.alpha_composite(gr);use(im)
 if 5.72<=t<5.95:       # impact ticks
  for i in range(8):
   a=i*pi/4+.3;line([(C+38*cos(a),C-10+30*sin(a)),(C+46*cos(a),C-10+37*sin(a))],'fff6cb',2)
 return im
# ------------------------------------------------ the avenger
S=226
@lru_cache(64)
def sprite(turn,roll,hop,mood):
 im=fish(turn,roll,0,hop,None if mood=='open' else mood).resize((S,S),Image.Resampling.LANCZOS)
 al=im.getchannel('A').point(lambda v:255 if v>127 else 0)
 im=im.convert('RGB').point(lambda v:min(255,round(v*1.1))).quantize(56,dither=0).convert('RGBA');im.putalpha(al);return im
GX=172
def avenger(t):
 _,_,_,A,p=move(t)
 a=clamp((t-.35)/1.35);b=clamp((t-8.45)/1.25);aside=ease((t-6.45)/.5)
 x=GX-(GX+95)*(1-a)+98*aside+280*b
 walk=(0<a<1) or (0<b<1) or (0<aside<1)
 turn=1.25*(1-ease((t-1.55)/.4))+1.5*ease((t-8.15)/.35)
 roll=(7*sin(t*13) if walk else 0)-A*5*sin(p)
 y=-abs(5*sin(t*13)) if walk else 0
 y+=2*sin(2*pi*t/2)*(not walk)-A*4*abs(sin(p))
 m='open'
 if 2.2<t<6.4:m='smug'
 if 6.4<=t<7.55:m='shut'
 if 7.55<=t<8.4:m='smug'
 return x-A*9*sin(p),y,turn,roll,A*6*abs(sin(p)),m
def paw(im,x,y,s,ex,ey):
 use(im)
 line([(ex,ey),(x,y+3)],'16142e',19);line([(ex,ey),(x,y+3)],'3864a9',15);line([(ex,ey-3),(x,y)],'5585cc',4)
 dx,dy=ex-x,ey-y;d=max(1,math.hypot(dx,dy));cx,cy=x+dx/d*11,y+dy/d*11
 for r_,c in [(14,'321429'),(12,'b3182c'),(10,'d92330')]:ell(x,y,r_,r_-1,c)
 ell(x-3,y-4,5,3,'fb4533')
 for r_,c in [(6,'321429'),(4,'e8303a')]:ell(x-s*9,y-7,r_,r_,c)
 nx,ny=-dy/d,dx/d
 for q,c,r_ in [(0,'bb7761',6),(0,'fff0cf',5)]:
  for i in (-2,-1,0,1,2):ell(cx+nx*i*5,cy+ny*i*5,r_,r_,c)
 for i in range(3):
  u=i*pi/3;line([(x-4*cos(u),y+1-4*sin(u)),(x+4*cos(u),y+1+4*sin(u))],'ffe3a0')
# ------------------------------------------------ letter and card
def letter(im,t):
 o=bump(t,9.45,9.85,13.1,13.45)
 if o<=.01:return
 use(im)
 poly([(262,271),(386,244),(440,300),(330,321)],'ce7842');poly([(262,271),(386,244),(368,286)],'5a1f2c')
 q=1-2*o;f=29 if q>0 else 40;ax,ay=324+44*q,257+f*q
 poly([(262,271),(ax,ay+3),(386,244)],'863334');poly([(262,271),(ax,ay),(386,244)],'ffb961' if q>0 else 'e08a48')
 line([(264,271),(385,244)],'ffde93',2)
 for rr,c in [(11,'801829'),(9,'d93123'),(7,'97162b')]:ell(324+36*q,257+26*q,rr,max(2,(rr-2)*max(.35,abs(q))),c)
@lru_cache(1)
def note():
 im=canvas(124,104);use(im)
 rect(2,3,122,101,'2d1122');rect(0,0,122,101,'24406e');rect(1,1,120,99,'fff3d6');rect(4,4,114,93,'3864a9');rect(5,5,112,91,'fff3d6')
 def text(s,x,y,size,c):
  m=Image.new('L',(124,104));ImageDraw.Draw(m).text((x,y),s,255,ImageFont.truetype(FONT,size,index=3),anchor='mm')
  im.paste('#'+c,mask=m.point(lambda v:255 if v>120 else 0))
 text('兩清了',63,30,29,'b9c4d8');text('兩清了',62,29,29,'24406e')
 f=fish(.3,mood='smug').resize((54,54),Image.Resampling.LANCZOS);f.putalpha(f.getchannel('A').point(lambda v:255 if v>127 else 0))
 im.paste(f,(8,43),f);use(im);text('鱼蛋 敬上',86,64,13,'b81f33')
 for r_,c in [(9,'8c1a28'),(7,'d93123')]:ell(88,84,r_,r_-1,c)
 star(88,84,4,'ffd98a');return im
def show(im,t):
 z=(t-9.8)/.6;q=ease((t-12.75)/.45)
 if z<=0 or q>=1:return
 k=max(.08,back(z)*(1-q));m=ease(z)*(1-q);c=note()
 c=c.resize((max(4,round(124*k)),max(4,round(104*k))),0).rotate(-5+1.5*sin((t-10)*2.6),0,expand=True)
 x=294+(284-294)*m;y=203+(88-203)*m+1.5*sin(t*3)*m;im.paste(c,(round(x-c.width/2),round(y-c.height/2)),c)
def render(k):
 t=k/FPS;gx,gy,ang,A,p=move(t);im=hearth(t*12/T)
 fx,fy,turn,roll,hop,mood=avenger(t);on=-90<fx<530
 sh=radial(GX+gx,258,52,8)*.8
 if on:sh=np.maximum(sh,radial(fx,247,72,11)*.85)
 im=Image.fromarray((np.asarray(im)*(1-sh)).clip(0,255).astype('uint8'));letter(im,t)
 if on:
  f=sprite(round(turn,2),round(-roll*.012,3),round(hop,1),mood).rotate(-roll,Image.Resampling.NEAREST,center=(S//2,S*.92))
  im.paste(f,(round(fx-S/2),round(248+fy-S*.93)),f)
 im.paste(fg,mask=fg)
 cx,cy=GX+gx,262+gy-141+C          # globe centre in the scene
 obj=canvas(W,H);g=globe3(k);obj.paste(g,(round(cx)-C,round(cy)-C),g.getchannel('A').point(lambda v:255 if v else 0))
 if abs(ang)>.05:obj=obj.rotate(ang,Image.Resampling.NEAREST,center=(cx,cy+30))
 im.paste(obj,mask=obj)
 grab=bump(t,2.25,2.7,6.3,6.6);clap=bump(t,6.75,7.0,7.85,8.1);h=max(grab,clap)
 if h>.02:
  for s in (-1,1):
   e=ang*pi/180;hx,hy=s*51,34
   tx=cx+hx*cos(e)+(hy-30)*sin(e);ty=cy+30-hx*sin(e)+(hy-30)*cos(e)
   sx_,sy_=fx+s*63,186+fy
   ux,uy=fx+s*(13+11*abs(cos((t-7.0)*pi*2.5))),190
   if clap>grab:tx,ty=ux,uy
   paw(im,round(sx_+(tx-sx_)*h),round(sy_+(ty-sy_)*h),s,sx_+s*4,sy_-4)
  use(im)
  if clap>.9 and abs(cos((t-7.0)*pi*2.5))<.35:
   for i in range(7):
    a=pi+i*pi/6;line([(fx+22*cos(a),180+22*sin(a)),(fx+30*cos(a),180+30*sin(a))],'fff6cb',2)
 im=im.rotate(6).crop((40,40,400,280));show(im,t);return im
if __name__=='__main__':
 if sys.argv[1]=='all':
  from multiprocessing import Pool
  with Pool(int(__import__('os').environ.get('JOBS','2'))) as pool:
   for im in pool.imap(render,range(N),chunksize=4):sys.stdout.buffer.write(im.tobytes())
 else:
  ks=[int(float(v)*FPS) for v in sys.argv[1:]];o=Image.new('RGB',(1440,320*((len(ks)+2)//3)))
  for i,k in enumerate(ks):o.paste(render(k).resize((480,320),0),(i%3*480,i//3*320))
  o.save('v.png')
