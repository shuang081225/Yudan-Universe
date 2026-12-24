import numpy as np
from PIL import Image
from numpy import sin,cos,pi
parts=[]
def rgb(c):return np.array(list(bytes.fromhex(c)))
def add(x,y,z,c):
 x,y,z=np.broadcast_arrays(x,y,z)
 p=np.stack([x,y,z],-1)
 n=np.cross(np.gradient(p,axis=0),np.gradient(p,axis=1))
 n/=np.maximum(.00001,np.linalg.norm(n,axis=2,keepdims=True))
 parts.append((p.reshape(-1,3),n.reshape(-1,3),np.broadcast_to(rgb(c) if type(c)==str else c,p.shape).reshape(-1,3)))
blue='3864a9';deep='204078';milk='fff5e1';ink='16142e';ice='90e4ff'
def egg(x,y,z,a,b,d,c,k=0,l=0):
 u,v=np.mgrid[-1.57:1.57:complex(0,int(b*6+13)),0:6.29:complex(0,int(max(a,d)*12+14))]
 add(x+a*cos(u)*sin(v)+k*sin(u),y+b*sin(u),z+d*cos(u)*cos(v)+l*sin(u),c)
u,v=np.mgrid[-1.57:1.57:480j,-pi:pi:790j]
r=40*cos(u)**.78*(1+.09*sin(u))
add(r*sin(v),7+52*sin(u),.93*r*cos(v),np.where((cos(v)>.51-.23*sin(u)-.6*sin(u)**10)[...,None],rgb(milk),rgb(blue)))
def face(x,y,a,b,c,h=0,k=0):
 u,v=np.mgrid[-1.57:1.57:complex(0,int(b*8+10)),0:6.29:complex(0,int(a*12+14))]
 X=x+a*cos(u)*sin(v)+k*sin(u);Y=y+b*sin(u)
 s=(Y-7)/52
 Z=.93*np.sqrt((40*(1-s*s)**.39*(1+.09*s))**2-X**2)
 add(X,Y,Z+.45+h+.45*cos(u)*cos(v),c)
def lock(points,c,c2=None):
 from scipy.interpolate import CubicSpline
 t=np.linspace(0,1,220)[:,None];v=np.linspace(0,6.29,160)[None,:]
 x,y,z,w=[i[:,None] for i in CubicSpline(np.linspace(0,1,len(points)),points)(t[:,0]).T]
 f=t[...,None]**1.08
 add(x+w*sin(v),y,z+w*cos(v)*.81,rgb(c)*(1-f)+rgb(c2 or c)*f)
for s in [-1,1]:
 egg(s*20,59,4,10,5,11,deep)
 egg(s*41,14,0,6,12,7,blue,s*6,-3)
 egg(s*10,50,-42,8.5,10,6.6,blue,s*8,-6)
 for i in [-1,0,1]:egg(s*20+i*4.4,60,11,3.7,3.6,5,blue)
 egg(s*38,-6,-2,3,4,3,deep,-s*2)
 for i in range(3):egg(s*(37+3*i),-7-i*.4,3,3.5,3.3,4,milk)
 
 egg(s*39,-10,0,9,5,7,milk,-s*6)
 egg(s*39,-12,0,9.5,4.5,7.4,blue,-s*6)
 face(14*s,-12.6,9.4,8.3,ink)
 face(14*s,-11.4,8.6,7.8,'fffdf5',.55)
 face(13.5*s,-11.4,5.65,7.38,'101737',1)
 face(13.5*s,-11,5.05,6.95,'1d4686',1.45)
 face(13.5*s,-9,4.8,4.85,'337ec3',1.85)
 face(13.5*s,-11.8,2.05,4.2,'060e26',2.2)
 face(13.5*s,-6.65,3.62,2.35,'88ddff',2.7)
 face(13.5*s-1,-16.1,1.6,1.6,'ffffff',3)
 face(13.5*s+2.7,-9.8,.68,.72,'ffffff',3)
 face(21*s,-4.1,3.8,1.8,'ffb6aa',.7)
 for i in [-1,1]:face(21*s+i,-4.1,.4,.88,'fff5e9',1.3,-.25)
 face(12*s,-23,2.6,.58,ink,.7,2*s)
 egg(9.45*s,-.15,36.3,6,3.25,3.4,blue,2.3*s,-1.5)
 lock([(s*x,y,z,w) for x,y,z,w in [(22,-32,9,3),(31,-6,16,7),(34,8,26,6),(35,22,26,4),(29,27,29,.1)]],deep,ice)
 lock([(s*x,y,z,w) for x,y,z,w in [(24,-32,9,2),(31,-6,20,7),(27,8,33,5),(25,18,34,3.6),(30,20,32,.1)]],blue,ice)
 lock([(s*x,y,z,w) for x,y,z,w in [(12,-41,11,4),(26,-29,18,10),(30,-10,22,8),(29,1,30,6),(21,7,34,.1)]],deep,blue)
 lock([(s*x,y,z,w) for x,y,z,w in [(8,-40,14,5),(16,-30,25,7),(24,-18,26,4),(25,-13,27,.1)]],deep,blue)
for i in np.arange(-1.9,2,.32):face(i,1-.19*i*i,.34,.35,'883837',2)
lock([(-3,-42,13,3),(-4,-31,28,9),(-3,-22,35,7),(0,-16,38,4),(5,-13,38,.2)],blue,ice)
lock([(-8,-38,15,3),(-10,-26,32,5),(-8,-18,36,2),(-4,-13,38,.1)],deep,ice)
egg(0,-1,-37,3,15,5,blue)
egg(0,44,-34,4,13,6,blue,0,-5)

nb=sum(len(p[0]) for p in parts)
u,v=np.mgrid[.01:48:240j,-pi:pi:1250j]
a=np.floor(u/4)
c=np.where((u%4<.52),.69,1)*np.where(np.cos(v*63+.1*sin(u*1.57))>.84,.72,1)*np.where(u%4>3.35,1.16,1)*(.97+.06*sin(31*v+a*pi))
add(u*sin(v),-64+u*.59,u*cos(v),c[...,None]*rgb('ecb769'))
egg(0,-35.6,0,48,1.5,48,'854325')
u,v=np.mgrid[0:6.29:36j,-pi:pi:1250j]
w=47+1.25*cos(u)
add(w*sin(v),-35.8+1.4*sin(u),w*cos(v),rgb('f9bd68')*np.where(cos(v*104+u*.35)>.78,.68,1)[...,None])
main=parts[:]
flat=lambda ps:np.ascontiguousarray(np.concatenate([np.concatenate(a) for a in zip(*ps)],1),dtype='f')
SP=8;dizzy=[]
for q in range(SP):
 parts.clear()
 for s in [-1,1]:
  face(13.7*s,-11.4,9.6,9.2,'16142e',2.6)
  face(13.7*s,-11.4,8.5,8.1,'fffdf5',3.1)
  for a in np.linspace(.3,11.6,75):
   e=.62*a
   face(13.7*s+s*e*cos(a-q*2*pi/SP),-11.4+e*sin(a-q*2*pi/SP),1.05,1.05,'1d3f86',3.8)
 face(0,1.5,3.2,3.4,'883837',2.6);face(0,2.6,2,1.7,'f08a80',3)
 dizzy.append(flat(parts))
parts.clear()
for s in [-1,1]:
 face(14*s,-12,9.9,9.4,'4a78c0',2.8)
 for i in np.arange(-7,7.1,.5):face(14*s+i,-9+2.6*(1-(i/7)**2),1,1,'16142e',3.6)
shut=flat(parts)
parts.clear()
for s in [-1,1]:
 for i in np.arange(-9,9.1,.6):
  e=-13.6-.20*i
  for y in np.arange(-22,e,1.1):face(14*s+s*i,y,1,1,'4a78c0',2.9)
  face(14*s+s*i,e,1.1,1.1,'16142e',3.7)
 face(22*s,-2.6,4.6,2.3,'ff86a4',2.2)
for i in np.arange(-5,5.1,.4):face(i,2.4-.11*i*i+.12*i,.8,.8,'883837',2.4)
smug=flat(parts)
parts[:]=main
import ctypes as ct
lib=ct.CDLL('./raster.so')
lib.draw.restype=None
lib.draw.argtypes=[ct.c_void_p,ct.c_int,ct.c_float,ct.c_void_p]
data=np.ascontiguousarray(np.concatenate([np.concatenate(a) for a in zip(*parts)],1),dtype='f')
del parts

body=data[:nb].copy();hat=data[nb:].copy()
def rot(p,ax,ang):
 c,s=np.cos(ang),np.sin(ang);i,j={'z':(0,1),'x':(1,2)}[ax]
 q=p.copy()
 for o in (0,3):
  q[:,o+i]=c*p[:,o+i]-s*p[:,o+j];q[:,o+j]=s*p[:,o+i]+c*p[:,o+j]
 return q
def fish(t,roll=0,pitch=0,lift=0,mood=None):
 h=hat.copy();h[:,1]+=36
 h=rot(rot(h,'x',pitch),'z',roll);h[:,1]+=-36-lift
 b=body
 if pitch<-.2:
  q=body.copy();q[:,1]+=36+lift;q=rot(rot(q,'z',-roll),'x',-pitch)
  b=body[~((q[:,1]<1)&(np.hypot(q[:,0],q[:,2])<48))]
 ps=[b]+([shut] if mood=='shut' else [smug] if mood=='smug' else [dizzy[mood%SP]] if mood is not None else [])+[h]
 d=np.ascontiguousarray(np.concatenate(ps),dtype='f')
 img=np.zeros((576,576,4),'uint8')
 lib.draw(ct.c_void_p(d.ctypes.data),len(d),ct.c_float(t),ct.c_void_p(img.ctypes.data))
 return Image.fromarray(img)
