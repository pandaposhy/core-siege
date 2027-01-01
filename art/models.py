from kit import *
import math
D=math.degrees
# ---- palette ----
dark=lambda:mat('#2a3348',.55,.38); gun=lambda:mat('#55617a',.8,.28); steel=lambda:mat('#aab6cb',.85,.24); cream=lambda:mat('#e9eef8',0,.3)
gold=lambda:mat('#ffc24a',.75,.24); black=lambda:mat('#10141f',.3,.4)
def glow(h,e=5): return mat(h,0,.35,.25+e*.16)
A={}   # name -> (half size, px, rotating?, fn)
def reg(n,half,fn,px=3,rot=True): A[n]=(half,px,rot,fn)

# ================= Tower pedestals (round, never square) =================
def pedestal(t):
    body=mat(['#3b4763','#465475','#56668c','#4a4468'][t],.35,.36); lip=[gun(),steel(),steel(),gold()][t]
    cyl(0,0,2,14.6,4,body,1.6); tor(0,0,4,12.6,1.1,lip); cyl(0,0,4.2,11,1.6,dark(),.6)
    n=[4,6,8,8][t]
    ring(n,14.2,lambda x,y,a,i:(ball(x,y,2.4,1.9,lip,(1,1,.9))),math.pi/n)
    if t>=1: ring(n,11.8,lambda x,y,a,i:ball(x,y,5,.7,glow('#9fe8ff',2.2)))
    if t==3: ring(4,14.8,lambda x,y,a,i:box(x,y,3,5,7,4.5,gold(),1.6,(0,0,D(a))))
for t in range(4): reg(f'ped{t}',18,lambda t=t:pedestal(t),rot=False)

# ================= Tower heads (face +X) =================
def turret(c,r=7.5,z=7):
    cyl(0,0,z-1.5,r+1,4,dark(),1.2); ball(0,0,z,r,mat(c),(1,1,.72)); tor(0,0,z-.5,r*.98,.55,gun())
def cannon(v):
    c='#ffa62e'
    if v=='minigun':
        turret(c,8); barrel(3,9,0,9,4.6,dark(),1.2)
        ring(6,2.9,lambda y,z,a,i:barrel(7,19,y,9+z,1.15,steel(),.3)); [barrel(x,x+1.3,0,9,4.5,gold(),.4) for x in (11,16)]
        cyl(-5,6.5,8,4,5,mat('#d9443a'),1.2); cyl(-5,-6.5,8,4,5,mat('#d9443a'),1.2); ball(-2,0,12,2.6,glow('#fff0b0',2))
    elif v=='railgun':
        turret(c,8)
        for s in (-1,1): box(8.5,s*2.9,10,23,2.5,4,steel(),1); box(-4,s*6.4,8,9,3.4,5,mat('#3d4a68',.4),1.4)
        barrel(-2,17,0,9,1.2,glow('#7fe9ff',6)); [box(x,0,10,2,8.6,3.4,gold(),.8) for x in (1,7,13)]; ball(-4,0,12,3,glow('#7fe9ff',3))
    else:
        t=int(v); turret(c,7.2+t*.6)
        ys=(0,) if t==0 else (-3,3)
        for y in ys: barrel(3,16,y,9,1.9 if t else 2.5,gun(),.5); barrel(13,17.5,y,9,2.7 if t else 3.4,dark(),.7); barrel(4,7,y,9,2.8 if t else 3.5,mat('#e07a1c'),.7)
        ball(-1.5,0,11.6,2.5,cream(),(1.2,1,.7)); box(-7,0,8,4,8+t*2,4,mat('#e07a1c'),1.5)
def mortar(v):
    c='#ff6a3c'; k={'0':1,'1':1.1,'cluster':1,'napalm':1.1}[v]
    cyl(0,0,6,10.4,4,dark(),1.4); 
    ring(4,9.5,lambda x,y,a,i:ball(x,y,7,2.2,gun()),math.pi/4)
    if v=='cluster':
        for x,y in ((5,0),(-2.5,4.6),(-2.5,-4.6)): cyl(x,y,11,4.6,9,mat(c),1.2); tor(x,y,15.5,3.9,1,gold()); cyl(x,y,15.7,3,.5,black(),0)
    else:
        cyl(-1,0,9,8.6*k,7,mat(c),2); cyl(2.5,0,13,6.6*k,8,mat('#8b93a8',.7,.3),1.4,(0,18,0)); tor(3.7,0,17,5.6*k,1.5,mat(c) if v!='napalm' else gold(),(0,18,0))
        cyl(3.8,0,17.2,4.4*k,.8,black() if v!='napalm' else glow('#ff7a1e',5),0,(0,18,0))
        if v in '1': [ball(-7,s*5,9,2.4,gold()) for s in (-1,1)]
        if v=='napalm': [ (ball(-6.5,s*6.5,9,3.6,mat('#c92b1f'),(1.3,1,1)),tor(-6.5,s*6.5,9,3.3,.6,gold(),(0,90,0))) for s in (-1,1)]
def tesla(v):
    y='#ffe14d'; cu=mat('#d98244',.9,.25); cyl(0,0,6,8.5,5,dark(),1.4)
    n={'0':2,'1':3,'storm':3,'overload':4}[v]
    for i in range(n): tor(0,0,7+i*2.6,8.6-i*1.5,1.35,cu)
    zt=8+n*2.6
    if v=='storm':
        ring(3,9.5,lambda x,y_,a,i:(cyl(x,y_,8,1.4,8,gun(),.4),ball(x,y_,13,3,glow('#fff07a',2.6)),tor(x,y_,11,2.5,.6,gold())))
        ball(0,0,zt,4.4,glow('#fff6b8',3))
    elif v=='overload':
        ball(0,0,zt+1,6.2,glow('#ffe34d',2.6)); tor(0,0,zt+1,7.2,1.1,gold()); ring(4,9.6,lambda x,y_,a,i:tube([(x,y_,5),(x*1.05,y_*1.05,12),(x*.7,y_*.7,18)],1.2,steel(),.4))
    else:
        ball(0,0,zt,4.2+(v=='1')*.9,glow(y,2.2)); tor(0,0,zt-1,4.9+(v=='1'),.9,steel())
        if v=='1': ring(3,10,lambda x,y_,a,i:ball(x,y_,8,1.8,gold()))
def flak(v):
    c='#35c8ea'; cyl(0,0,5.5,9,4,dark(),1.2); box(-2,0,9,13,13,7,mat(c),3.4); ball(-3,0,12.5,3,cream(),(1.3,1,.6))
    if v=='barrage': ys=(-6.4,-2.2,2.2,6.4)
    elif v=='1': ys=(-5.6,0,5.6)
    else: ys=(-4,4)
    for y in ys: barrel(3,15,y,10,1.5,gun(),.4); barrel(13,17,y,10,2.1,dark() if v!='barrage' else gold(),.5); barrel(4,7,y,10,2.2,steel(),.5)
    if v in('1','barrage'): [box(-5,s*8,8,8,4,5,mat('#1b87b8'),1.6) for s in(-1,1)]
    if v=='seeker':
        cyl(-5,0,14,6,1.4,steel(),.5); ball(-5,0,15.4,2.4,glow('#8df3ff',4)); tube([(-5,0,15),(0,0,18),(2,0,17)],.7,gun()); [ball(1,s*7,9,2.3,glow('#8df3ff',3)) for s in(-1,1)]
def missile(x,y,z,l,r,body,tip):
    barrel(x-l/2,x+l/2,y,z,r,body,.5); cyl(x+l/2+r*1.1,y,z,r*.98,r*2.3,tip,.2,(0,90,0),r*.12); barrel(x-l/2,x-l/2+1.4,y,z,r*1.12,gold(),.3)
    for s in(-1,1): box(x-l/2+1.6,y+s*r*1.2,z,3.2,r*1.1,.9,tip,.4)
def sam(v):
    c='#5d8bff'; cyl(0,0,5.5,9,4,dark(),1.2); ball(-2,0,7,7.5,mat(c),(1,1,.6)); red=mat('#ff4d5e')
    if v=='titan':
        box(-1,0,9,18,10,3,mat('#3452b8'),1.4); missile(0,0,13,19,4.3,cream(),red); [box(-2,s*6,11,8,2.6,5,mat(c),1) for s in(-1,1)]
    else:
        ys={'0':(-4.6,4.6),'1':(-4.9,4.9),'hydra':(-7,0,7)}[v]
        for y in ys: box(-.5,y,9,16,6,3.6,mat('#3452b8'),1.4); missile(.5,y,12,12+(v=='1')*2,2.3+(v=='1')*.3,cream(),red)
        if v=='1': ball(-8,0,9,2.6,glow('#9ec0ff',3))
        if v=='hydra': [ball(-9,y,9,1.8,glow('#9ec0ff',3)) for y in ys]
def sludge(v):
    g='#8fe63a'; gg=glow('#a8ff3c',1.6); cyl(0,0,6,9.5,4,dark(),1.3); ball(-2.5,0,9,8,gg if v!='plague' else glow('#c6ff3a',1.4),(1,1,.75)); tor(-2.5,0,9,8.1,1.1,gun())
    tor(-2.5,0,9,8.1,.9,gun(),(90,0,0)); tor(-2.5,0,9,8.1,.9,gun(),(90,0,90))
    barrel(3,14,0,9.5,3.6,mat('#4f9a24'),1); barrel(12.5,16.5,0,9.5,4.6,gun(),1); barrel(15.9,16.8,0,9.5,3.2,gg,.2)
    if v in('1','acid'): [cyl(-8,s*7.5,8,3.2,7,mat('#4f9a24') if v=='1' else mat('#ffd23f'),1.2) for s in(-1,1)]
    if v=='acid': tube([(-8,7.5,11),(-2,9,13),(5,4,12)],1,gold()); tube([(-8,-7.5,11),(-2,-9,13),(5,-4,12)],1,gold())
    if v=='plague': ring(7,8.5,lambda x,y,a,i:ball(x-2.5,y,10,1.9+.5*(i%2),mat('#b04fd8')))
def gravity(v):
    p='#a45cff'; cyl(0,0,5.5,9.5,4,dark(),1.3)
    n={'0':3,'1':4,'singularity':3,'stasis':6}[v]
    def prong(x,y,a,i): tube([(x,y,5),(x*1.25,y*1.25,10),(x*1.05,y*1.05,15),(x*.6,y*.6,17)],2,mat(p) if v!='stasis' else mat('#6f7dff'),.45); ball(x*.58,y*.58,17,1.2,glow('#f0d8ff',4))
    ring(n,9.6,prong)
    if v=='singularity': ball(0,0,12,5.6,black()); tor(0,0,12,7.6,1.2,glow('#d08bff',5),(14,8,0)); tor(0,0,12,9.6,.5,glow('#ffc2f5',4),(14,8,0))
    else: ball(0,0,12,4.6+(v=='1')*.8,glow('#b87bff' if v!='stasis' else '#8ea2ff',2.4)); tor(0,0,12,6.9,.7,gold() if v=='stasis' else steel(),(18,10,0))
def vine(v):
    st=mat('#3fa35a'); lf=mat('#67d97a'); cyl(0,0,5,10,4,mat('#7a5433',0,.7,noise=6),1.6); ball(0,0,6.5,8.6,mat('#3c5a2c',0,.8,noise=9),(1,1,.35))
    n={'0':4,'1':6,'strangler':6,'thicket':9}[v]
    ring(n,8.5,lambda x,y,a,i:(ball(x*1.05,y*1.05,8,4.6,lf if i%2 else st,(1.25,.62,.35),(0,-14,D(a)))))
    def coil(x,y,a,i): tube([(x*.2,y*.2,7),(x*.9,y*.9,14),(x*1.25-y*.3,y*1.25+x*.3,16),(x*1.0-y*.8,y*1.0+x*.8,13)],1.7,mat('#2f8a4b') if v!='strangler' else mat('#8a2f5e'),.35)
    ring(3 if v!='thicket' else 5,8,coil,.5)
    c={'0':'#ff7fb0','1':'#ff7fb0','strangler':'#ff3d6e','thicket':'#ffd24a'}[v]; r=3.4+(v!='0')*.8
    ring(6,r*1.05,lambda x,y,a,i:ball(x,y,14,r*.85,mat(c),(1.15,.75,.5),(0,-20,D(a)))); ball(0,0,15,r*.66,glow('#fff3a0',1.5))
    if v=='strangler': ring(8,10.5,lambda x,y,a,i:cyl(x,y,9,1.1,5,cream(),.1,(0,70,D(a)),.1))
def mine(v):
    c={'0':'#ff7447','1':'#ff7447','chainmine':'#ffb32e','depth':'#3d78d8'}[v]
    tor(0,0,1.5,12,1.8,mat('#f2f5fb'),(0,0,0)); ring(4,12,lambda x,y,a,i:box(x,y,1.8,5,4.4,4.2,mat('#ff4d4d'),1.3,(0,0,D(a)+90)))
    ball(0,0,4,8.8,mat(c),(1,1,.9)); tor(0,0,4,8.9,.9,gun()); n=8 if v!='0' else 6
    ring(n,9,lambda x,y,a,i:(cyl(x*.98,y*.98,6,1.5,4.4,steel(),.4,(0,62,D(a)),1),ball(x*1.2,y*1.2,7,1.2,gold())))
    ring(4,5,lambda x,y,a,i:cyl(x,y,11,1,3,steel(),.3)); cyl(0,0,12,3.2,2,gun(),.6)
    if v=='chainmine': ring(4,7.2,lambda x,y,a,i:tor(x,y,10,1.9,.6,steel(),(40,0,D(a))),.4)
    if v=='depth': tor(0,0,10,5.8,1,gold())
    if v=='1': tor(0,0,10.6,5,.7,gold())
SP={'cannon':('minigun','railgun'),'mortar':('cluster','napalm'),'tesla':('storm','overload'),'flak':('barrage','seeker'),'sam':('hydra','titan'),'sludge':('acid','plague'),'gravity':('singularity','stasis'),'vine':('strangler','thicket'),'mine':('chainmine','depth')}
for k,f in (('cannon',cannon),('mortar',mortar),('tesla',tesla),('flak',flak),('sam',sam),('sludge',sludge),('gravity',gravity),('vine',vine),('mine',mine)):
    for v in ('0','1')+SP[k]: reg(f'{k}_{v}',20 if k!='mine' else 17,lambda f=f,v=v:f(v),rot=k in('cannon','mortar','flak','sam','sludge'))

# ================= Walls: round bastions joined by chunky links =================
def wmat(l): return [mat('#a8653a',.3,.7,noise=5),mat('#8d8378',.4,.6,noise=4),mat('#77859c',.6,.45),mat('#8fa0bb',.7,.32),mat('#c3d0e6',.75,.22)][l]
def wall(l,spec=None,mk=0):
    m=wmat(l); R=13.2
    if l==0:
        cyl(0,0,4,R,8,mat('#6e4128',.3,.8,noise=6),2.4); tor(0,0,7,10,3.4,mat('#2c2f38',0,.85)); ball(2,1,8,5.6,m,(1.2,.9,.6)); box(-4,-5,9,9,5,3,wmat(1),1.2,(8,0,35)); box(5,-4,9.5,7,3,2.5,mat('#c4783f',.3,.7,noise=5),1,(0,10,-50)); barrel(-7,3,6.5,10,1.6,gun(),.4)
        return
    cyl(0,0,5,R,10,mat(['','#5d5650','#475268','#56647e','#6a7a98'][l],.5,.45),2.2); tor(0,0,9.6,10.6,1.9,m); cyl(0,0,9.5,9,3,m,1.2)
    n=[0,5,6,8,8][l]
    ring(n,10.6,lambda x,y,a,i:ball(x,y,11,1.35,steel() if l>1 else mat('#c4783f',.5,.5)))
    if l==1: box(0,0,11,13,4,1.6,mat('#a8653a',.3,.7,noise=5),.7,(0,0,30)); box(0,0,11.5,13,4,1.6,mat('#98a0aa',.6,.5),.7,(0,0,-50))
    if l==2: cyl(0,0,11,5,2,mat('#56647e',.6,.4),.8)
    if l==3: [box(0,0,11.4,16,3.4,2,mat('#5f708f',.7,.3),.9,(0,0,a)) for a in (45,-45)]; ball(0,0,12,2.8,steel(),(1,1,.7))
    if l==4 and not spec: cyl(0,0,11.4,6.4,2.4,mat('#7f93b8',.7,.25),1); tor(0,0,12.4,4.2,.7,glow('#8fe6ff',2)); ball(0,0,12.6,2.4,cream(),(1,1,.6))
    if spec=='fortress':
        cyl(0,0,12,7.6,4,mat('#5a72a8',.6,.28),1.5); tor(0,0,14,6,1,gold() if mk>=3 else steel())
        ring(4,12.4,lambda x,y,a,i:box(x,y,9,6,8,10,mat('#8fa0bb',.7,.3),1.8,(0,0,D(a))),math.pi/4)
        ring(mk+1,3.2 if mk else 0,lambda x,y,a,i:ball(x,y,14.6,1.8,glow('#7fe9ff',3)))
        if mk>=2: tor(0,0,11,12.6,.8,gold())
    if spec=='spiked':
        cyl(0,0,12,6.8,3,mat('#8a2a36',.5,.35),1.2); n=6+mk*2; red=mk>=2
        ring(n,14,lambda x,y,a,i:cyl(x,y,8,2.5,8.5,cream() if not red else mat('#ff6a4a',.2,.35,.35),.1,(0,90,D(a)),.15))
        ring(3+mk,3.6,lambda x,y,a,i:cyl(x,y,15,1.5,5,steel(),.1,(0,0,0),.1)); 
        if mk>=3: tor(0,0,13,6.6,.8,gold())
for l in range(5): reg(f'wall_{l}',19,lambda l=l:wall(l),rot=False)
for sp in('spiked','fortress'):
    for mk in range(4): reg(f'wall_{sp}{mk}',19,lambda sp=sp,mk=mk:wall(4,sp,mk),rot=False)
def link(l,sp=None):
    m=wmat(l)
    if l==0: [barrel(-11,11,y,4+abs(y)*.2,2,mm,.5) for y,mm in((-4,m),(0,gun()),(4,mat('#6e4128',.3,.8,noise=6)))]; return
    barrel(-11,11,0,4,5.6,mat(['','#5d5650','#475268','#56647e','#6a7a98'][l],.5,.45),.6); barrel(-3.4,3.4,0,4,6.6,m,1)
    if sp=='fortress': [barrel(x,x+1.4,0,4,6.9,gold(),.3) for x in(-5,3.6)]
    if sp=='spiked': [cyl(0,s*7.6,5,1.8,5,cream(),.1,(-s*90,0,0),.1) for s in(-1,1)]
for l in range(5): reg(f'link_{l}',12,lambda l=l:link(l),rot=False)
for sp in('spiked','fortress'): reg(f'link_{sp}',12,lambda sp=sp:link(4,sp),rot=False)

# ================= Enemies: a red ground swarm and a violet air fleet of scrap machines =================
def leg(x,y,z,l,w,swing,m,foot):
    s=1 if y>0 else -1; k=swing
    tube([(x,y,z),(x+k*.5,y+s*l*.55,z+3),(x+k,y+s*l,.5)],w,m,.55); ball(x+k,y+s*l,1,w*.8,foot)
def eyes(x,y,z,r,c='#fff2a8'): [ball(x,s*y,z,r,glow(c,4)) for s in(-1,1)]
def crawler(f):
    p=math.sin(f*math.pi/2); q=math.cos(f*math.pi/2)
    for i,x in enumerate((5,0,-5)):
        for s in(-1,1): leg(x,s*4,4,8.2,1.25,(p if (i+(s>0))%2 else -p)*2.6,mat('#5a1f38',.3),mat('#2c1020'))
    ball(-1,0,5.5,8.3,mat('#ff3f73'),(1.1,1,.72)); tube([(-9,0,9.6),(-1,0,12.2),(6,0,10)],.7,mat('#a81d4b')); ball(6.4,0,5.5,4.4,mat('#c22355'),(1,1.1,.8))
    [ball(-2,s*4.2,10,1.5,mat('#ff8fb0')) for s in(-1,1)]; eyes(8.8,2.4,7.6,1.35); [tube([(9,s*2.4,4),(12.6,s*3.2,4),(13.4,s*.9,4)],.8,cream(),.4) for s in(-1,1)]
def runner(f):
    p=math.sin(f*math.pi/2)
    for x,sg in((3,1),(-4,-1)):
        for s in(-1,1): leg(x,s*2,3.6,6.4,.95,p*sg*s*4.2,mat('#a34368',.3),mat('#3b1628'))
    ball(0,0,5,5,mat('#ff86b3'),(1.9,.72,.7)); tube([(-8,0,6),(0,0,8.6),(7,0,6.6)],.9,cream(),.5); eyes(7,1.7,6.8,1.1,'#aef6ff'); 
    for s in(-1,1): tube([(5,s*2.6,5),(10.5,s*4.4,5),(14,s*1.6,4)],1,steel(),.25); ball(-5,s*2.9,6.4,2.2,mat('#e0457c'),(1.8,.6,.5),(0,0,s*14))
def brute(f):
    p=math.sin(f*math.pi/2)
    for x,sg in((7,1),(-7,-1)):
        for s in(-1,1): ball(x+p*sg*s*2.2,s*11,3.4,4.7,mat('#4d1a30',.4),(1.25,.85,.8)); 
    ball(0,0,8,12.4,mat('#b32650'),(1.05,1,.62))
    plate([(8,-5),(12,0),(8,5),(-9,8),(-12,0),(-9,-8)],15.5,2.4,mat('#7d879c',.7,.34),1); ball(0,0,16,3.5,glow('#ff8a3c',2.4),(1.3,1,.5))
    for s in(-1,1): ball(3,s*10.5,10,5.2,mat('#8f9ab0',.7,.3),(1.3,.9,.8)); cyl(3,s*13,14,1.5,5,cream(),.1,(-s*50,0,0),.1); tube([(8,s*8,7),(15,s*8,7),(17,s*3.6,6)],2.1,mat('#69203c',.3),.55)
    ball(11.5,0,8,4.6,mat('#7c1a3b')); eyes(14.8,2.1,10,1.4,'#ffdf5a')
def sapper(f):
    p=math.sin(f*math.pi/2)
    for x,sg in((3.6,1),(-3.6,-1)):
        for s in(-1,1): leg(x,s*3.4,3.6,6.4,1.1,p*sg*s*2.6,mat('#6d431d',.3),mat('#2d1c10'))
    ball(0,0,7,7.3,mat('#ff9a1f')); [tor(0,0,7,7.3,.95,mat('#2b2532'),(0,0,0)),tor(0,0,7,7.3,.9,mat('#2b2532'),(90,0,0))]
    cyl(0,0,14.3,2.9,2.4,gun(),.5); ball(0,0,16,2,glow('#ff3b2e',4)); eyes(6.6,2.1,9,1.15,'#ffffff')
def rotor(x,y,r,c): tor(x,y,5,r,.95,mat(c)); cyl(x,y,4.4,1.4,3,gun(),.4); cyl(x,y,4,r*.95,.25,mat('#3b2a66',.2,.5),0)
def drone(f):
    for s in(-1,1): rotor(-3.4,s*6.4,3.9,'#8a4dff'); tube([(0,0,5),(-3.4,s*6.4,5)],1.2,gun())
    ball(1.4,0,6,4.5,mat('#c07bff'),(1.5,.9,.75)); ball(5.4,0,7,2.3,glow('#7ff4ff',3),(1.2,1.1,.7)); cyl(-6.6,0,5.5,1.7,3,gold(),.4,(0,90,0))
def bomber(f):
    plate([(13,0),(6,4.5),(-4,14.5),(-9,14),(-6,5),(-9.5,0),(-6,-5),(-9,-14),(-4,-14.5),(6,-4.5)],6,3.2,mat('#7b45f2'),1.5)
    ball(2,0,8,5.2,mat('#a679ff'),(1.9,.85,.6)); ball(7.4,0,9.6,2.5,glow('#7ff4ff',2.5),(1.4,1,.6)); tube([(5,0,10.5),(-7,0,10)],.8,gold())
    for s in(-1,1): barrel(-7.6,1.5,s*7.4,8,2.5,gun(),.8); barrel(-8.4,-7.4,s*7.4,8,2,glow('#ff8cf0',5),.2); ball(-5.6,s*13.4,8,1.6,glow('#ff4d6a',4)); ball(1.5,s*3.9,9,1.5,mat('#ff4d6a'))
def behemoth(f):
    p=math.sin(f*math.pi/2)
    for i,x in enumerate((13,4.5,-5,-14)):
        for s in(-1,1): leg(x,s*11,8,16-abs(i-1.5)*1.3,2.7,(p if (i+(s>0))%2 else -p)*3.4,mat('#571427',.4),gun())
    ball(-2,0,10,19,mat('#e01f45'),(1.12,.92,.62))
    for i,(x,w) in enumerate(((10,13),(1,16.5),(-8.5,15),(-17,9))): tube([(x-3,-w*.86,15),(x+1.5,-w*.45,21),(x+2.5,0,23),(x+1.5,w*.45,21),(x-3,w*.86,15)],2.5,mat('#8c96ac',.75,.3)); [cyl(x-1,s*w*.6,22,1.9,7,cream(),.1,(-s*38,0,0),.1) for s in(-1,1)]
    ball(-4,0,22,4.6,glow('#ffb03a',3),(1.3,1,.6)); tor(-4,0,22.4,5.6,1.1,gold(),(0,0,0),(1.25,1,1))
    ball(18.5,0,9,8,mat('#a3132f'),(1,1.1,.75)); eyes(23.5,3.9,13,1.9,'#ffe65a'); eyes(21,6.6,12.6,1.1,'#ffe65a')
    for s in(-1,1): tube([(16,s*9,8),(25,s*15,9),(32,s*11,7),(33,s*4.5,6)],3.2,mat('#c2183a',.2),.35); ball(25,s*14.4,10,4,mat('#8c96ac',.75,.3))
def carrier(f):
    plate([(26,0),(19,7.5),(4,11),(-7,22),(-17,23),(-15,10),(-22,6),(-22,-6),(-15,-10),(-17,-23),(-7,-22),(4,-11),(19,-7.5)],8,6,mat('#7a3fe0'),2.6)
    ball(3,0,12,10.5,mat('#a26bff'),(2,.82,.6)); box(-6,0,17,16,10,3,mat('#2b2147',.3),1.5); [box(x,0,18.7,1.4,7,.8,glow('#ffd25a',3),.3) for x in(-11,-7,-3,1)]
    ball(15,0,15.6,4,glow('#7ff4ff',2.6),(1.6,1,.6)); tube([(9,4.5,18),(-14,6.6,16)],.9,gold()); tube([(9,-4.5,18),(-14,-6.6,16)],.9,gold())
    for s in(-1,1):
        rr=(-12,s*16.5); cyl(rr[0],rr[1],11,5.4,3,gun(),1); tor(rr[0],rr[1],12.6,4.8,1.1,steel()); cyl(rr[0],rr[1],12.4,3.4,.6,glow('#ff8cf0',3),0)
        for y in(3.4,8): barrel(-24,-19,s*y,9,2.6,gun(),.7); barrel(-24.8,-23.8,s*y,9,2,glow('#ff8cf0',5),.2)
        ball(7,s*9,12,2.2,mat('#ff4d6a')); ball(22,s*4,12,1,glow('#ff4d6a',4))
for n,h,f,fr in(('crawler',16,crawler,4),('runner',16,runner,4),('brute',21,brute,4),('sapper',13,sapper,4),('behemoth',36,behemoth,4),('drone',12,drone,1),('bomber',17,bomber,1),('carrier',28,carrier,1)):
    for i in range(fr): reg(f'{n}_{i}',h,lambda f=f,i=i:f(i),px=3 if h<30 else 2.5)
def boat():
    plate([(15,0),(9,7),(-3,9),(-12,7.5),(-12,-7.5),(-3,-9),(9,-7)],3,6,mat('#8a5630',0,.6,noise=5),1.8); plate([(11.5,0),(7,5),(-3,6.6),(-9.6,5.4),(-9.6,-5.4),(-3,-6.6),(7,-5)],5.6,2,mat('#4c2d1a',0,.8),.6)
    [box(x,0,6.4,2,11,1,mat('#c08a52',0,.6),.4) for x in(-6,0,5)]; tube([(15,0,6),(18,0,9)],1.2,gold())
reg('boat',20,boat,px=2.5)

# ================= Bases =================
def reactor():
    cyl(0,0,3,43,6,mat('#34405c',.4,.4),2.5); tor(0,0,6,39.5,2.2,mat('#ffb02e',.3,.32)); cyl(0,0,7,35,5,mat('#232c42',.5,.4),2)
    ring(8,35,lambda x,y,a,i:(box(x,y,10,15,9.5,9,mat('#eef2fa') if i%2 else mat('#ffb02e'),3,(0,0,D(a))),ball(x*1.04,y*1.04,15,1.8,glow('#7fe9ff',4))))
    ring(8,25.5,lambda x,y,a,i:tube([(x*1.25,y*1.25,10),(x,y,15),(x*.72,y*.72,11)],2.3,mat('#4fb9d8',.5,.3)),math.pi/8)
    ring(4,30,lambda x,y,a,i:(cyl(x,y,12,5.4,11,mat('#8d9bb8',.7,.3),1.4),cyl(x,y,17.6,3.9,.8,black(),.2),tor(x,y,17.5,4.3,.8,steel())),math.pi/8)
    tor(0,0,12,20,2.8,steel()); cyl(0,0,9,18.5,4,black(),.5)
def reactor_rot():
    ring(3,16.2,lambda x,y,a,i:tube([(math.cos(a+t)*16.2,math.sin(a+t)*16.2,15) for t in(-.72,-.36,0,.36,.72)],2.1,mat('#ffc24a',.7,.25))); ring(3,16.2,lambda x,y,a,i:(ball(x,y,17,2.5,cream()),[ball(math.cos(a+t)*16.2,math.sin(a+t)*16.2,15,2.5,mat('#ffc24a',.7,.25)) for t in(-.72,.72)]))
def reactor_core(): ball(0,0,10,13.5,mat('#38cdf0',0,.12,.55,1)); ring(3,13.2,lambda x,y,a,i:tube([(x,y,10),(x*.72,y*.72,19),(0,0,24)],1,steel()))
def island():
    for i in range(11): a=i*2*math.pi/11; rock(math.cos(a)*35,math.sin(a)*35,3,9+(i%3)*1.4,mat('#8b8a95',0,.85,noise=4),i)
    cyl(0,0,6,36,8,mat('#a7a9b6',0,.8,noise=5),2); tor(0,0,10.5,33,1.5,mat('#cfd4e0',0,.6)); ring(16,33,lambda x,y,a,i:cyl(x,y,12,1.5,5,cream(),.4))
    for i,(r,c) in enumerate(((27,'#f4f6fb'),(23.5,'#ff4747'),(20.2,'#f4f6fb'),(17,'#ff4747'))): cyl(0,0,12+i*6,r,7,mat(c),1.4,r2=r-1.5)
    cyl(0,0,36,18.5,2,mat('#2d3850',.5),.8); tor(0,0,38.5,17.6,.8,steel()); ring(12,17.6,lambda x,y,a,i:cyl(x,y,37.5,.7,4,steel(),.1)); cyl(0,0,38,12,3,mat('#ffc24a',.6,.3),1)
    box(0,-37,10,9,9,9,mat('#ff6a4a'),2); box(0,-37,15,6,10,2,mat('#8a2f24'),.8)
def lamp():
    ball(0,0,8,8.4,mat('#ffdf7a',0,.15,.8,1)); [barrel(s*6,s*11.5,0,8,5.2,gold(),.8,7.4 if s>0 else None) for s in(1,)]; barrel(-11.5,-6,0,8,7.4,gold(),.8,5.2)
    for s in(-1,1): tube([(-7,s*7.4,9),(0,s*9.6,10),(7,s*7.4,9)],1,gun())
def station():
    cyl(0,0,4,41,7,mat('#36415f',.5,.36),2.4); tor(0,0,7,37,2,mat('#4fd0f0',.3,.3))
    ring(6,35,lambda x,y,a,i:(ball(x,y,10,9.4,mat('#edf1fa'),(1,1,.62)),tor(x,y,11,8.4,1.1,mat('#a45cff')),ball(x,y,15,3.5,glow('#7fe9ff',2.4),(1,1,.6))))
    ring(6,29,lambda x,y,a,i:barrel(-8,8,0,0,.1,steel()) if False else tube([(x*.66,y*.66,10),(x*1.1,y*1.1,10)],4,mat('#c6cfdf',.6,.3)))
    ring(6,38,lambda x,y,a,i:(box(x,y,8,6,14,4,mat('#2c58b8',.4,.25),1.2,(0,0,D(a))),[box(x+math.cos(a+1.57)*t,y+math.sin(a+1.57)*t,10.2,5,.7,.5,steel(),.1,(0,0,D(a))) for t in(-4,0,4)]),math.pi/6)
    cyl(0,0,10,23,7,mat('#dfe5f1'),2.4); tor(0,0,13.5,20,1.3,gold()); cyl(0,0,13,17.5,2,black(),.5)
def station_rot():
    tor(0,0,15,15.4,1.6,steel()); ring(6,15.4,lambda x,y,a,i:(ball(x,y,16,2.8,mat('#a45cff')),)); ring(6,15.4,lambda x,y,a,i:ball(x,y,18,1,glow('#7fe9ff',5)),math.pi/6)
def station_core(): ball(0,0,10,11,mat('#a555ff',0,.12,.5,1)); tor(0,0,12,11.4,.9,gold(),(20,12,0))
def clump(x,y,z,r,c,seed,n=12):
    """Leafy canopy: displaced lumps, darker and lower at the rim, bright on top."""
    rnd=random.Random(seed); L=lambda h:mat(h,0,.85,0,0)
    rock(x,y,z-2,r*.84,L(c[0]),seed+.5,(1,1,.6),.3)
    for i in range(n):
        u=(i+.5)/n; a=i*2.4+rnd.random()*.5; rr=r*math.sqrt(1-u)*.74; h=z+u*r*.6
        k=min(len(c)-1,int(u*len(c)*.9+rnd.random()*.9))
        rock(x+math.cos(a)*rr,y+math.sin(a)*rr,h,r*(.34+.06*rnd.random()),L(c[k]),seed*3+i+.3,(1,1,.7),.42)
G1=('#1f7a45','#2a9a52','#3dba5e','#6fdc6c','#b2f07a')
def tree_base():
    for i in range(9):
        a=i*.698+.2; tube([(math.cos(a)*18,math.sin(a)*18,8),(math.cos(a+.1)*32,math.sin(a+.1)*32,4),(math.cos(a-.08)*46,math.sin(a-.08)*46,0)],4.4,mat('#7a5433',0,.75,noise=5),.3)
    cyl(0,0,8,22,16,mat('#8a6038',0,.75,noise=5),4)
def great_tree():
    for i in range(8): a=i*.785+.15; clump(math.cos(a)*27,math.sin(a)*27,14+(i%2)*3,15+(i%3),G1,i,13)
    for i in range(5): a=i*1.257+.5; clump(math.cos(a)*14,math.sin(a)*14,26,12.5,G1[1:],i+20,11)
    rnd=random.Random(4)
    for i in range(16): a=rnd.random()*6.28; r=14+rnd.random()*24; ball(math.cos(a)*r,math.sin(a)*r,33-r*.3,1.7,glow('#ffe27a',2.4))
def tree_core(): 
    ring(6,7,lambda x,y,a,i:ball(x,y,8,5,mat('#a8f06a',0,.3,.3),(1.3,.7,.45),(0,-18,D(a)))); ball(0,0,10,5,glow('#f6ffc2',2.5))
reg('b_reactor',50,reactor,2.5,False); reg('b_reactor_rot',20,reactor_rot,2.5); reg('b_reactor_core',16,reactor_core,2.5,False)
reg('b_island',50,island,2.5,False); reg('b_lamp',14,lamp,3)
reg('b_station',50,station,2.5,False); reg('b_station_rot',20,station_rot,2.5); reg('b_station_core',14,station_core,2.5,False)
reg('b_tree',52,tree_base,2,False); reg('b_tree_top',48,great_tree,2.5,False); reg('b_tree_core',15,tree_core,2.5,False)

# ================= Scenery =================
def tree(i):
    pal=[G1,('#1c6e52','#249068','#37b57f','#6ddba0'),('#4c8a2c','#64ab35','#8bcf45','#c6ee6a'),G1,('#1a6640','#23854c','#34a65a','#59c968')][i]
    if i in(1,4):   # conifer: stacked star skirts
        for j,(r,z) in enumerate(((17.5,4),(13.5,10),(9.5,16),(5,21))):
            ring(9,r*.5,lambda x,y,a,k:cyl(x,y,z,r*.3,r*1.1,mat(pal[min(j,3)],0,.6),.8,(0,98,D(a)),.4),j*.35)
        ball(0,0,23,2.4,mat(pal[3],0,.5)); return
    o=[(0,0,16.5)] if i==0 else [(-4,3,12.5),(5,-4,12),(3,7,9)] if i==2 else [(0,-3,13),(-5,5,10),(7,4,10)]
    for j,(x,y,r) in enumerate(o): clump(x,y,8+j*2,r,pal,i*7+j,13 if r>12 else 9)
for i in range(5): reg(f'tree_{i}',21,lambda i=i:tree(i),2.5,False)
def boulder(i,c='#8f909c'): rock(0,0,4,[10,8,7,11][i],mat(c,0,.85,noise=4),i+3,(1,.85,.75)); rock(8-i,-6,2,4,mat(c,0,.85,noise=4),i+9)
for i in range(3): reg(f'rock_{i}',16,lambda i=i:boulder(i),2.5,False)
def asteroid(i): rock(0,0,0,15,mat(['#9a7a5e','#857a8c','#a8674a'][i],0,.85,noise=3),i+31,(1,.92,.9),.34); [ball(math.cos(a+i)*6,math.sin(a+i)*6,13.4,2.4+j*.6,mat('#4b3b35',0,.9),(1,1,.25)) for j,a in enumerate((0,2.2,4))]
for i in range(3): reg(f'ast_{i}',20,lambda i=i:asteroid(i),2.5,True)
def vent():
    cyl(0,0,1,14.6,3,mat('#2c6f88',.5,.4),1.2); tor(0,0,2.6,12.6,1.4,mat('#54d7f5',.4,.3)); cyl(0,0,1.6,11,3,glow('#1b6f92',.6),.3)
    ring(7,6,lambda x,y,a,i:box(x,y,3.6,9.6,2.6,1.2,mat('#a9c4d4',.7,.3),.5,(24,0,D(a)))); ball(0,0,4.4,2.8,mat('#54d7f5',.4,.3),(1,1,.7))
reg('vent',17,vent,3,False)
def barrel_prop(): cyl(-3,2,5,5,10,mat('#ffc22e'),1); tor(-3,2,10,4.3,.6,gun()); cyl(-3,2,10.3,3.5,.5,mat('#6a4b12'),.1); barrel(1,11,-5,4,4,mat('#77c42c'),.8)
def scrap(): tor(-2,2,3,6,2.4,mat('#2c2f38',0,.85)); ball(4,-4,3,4.4,mat('#a8653a',.3,.7,noise=5),(1.2,.8,.6)); tube([(-9,-5,2),(0,-7,5),(8,2,3)],1.3,gun()); cyl(7,6,2,3.4,2,steel(),.6)
def crystals(): [cyl(math.cos(a)*r,math.sin(a)*r,5,2.6,11,mat('#7dff9a',0,.2,.5,1),.3,(18*math.sin(a),18*math.cos(a),0),.5,6) for a,r in((0,0),(1,5),(2.6,5),(4.4,5.4))]
def shroom(): [ (cyl(x,y,3,1.4,6,cream(),.4),ball(x,y,6,r,mat(c),(1,1,.55)),ball(x+r*.3,y+r*.3,6+r*.5,r*.2,cream()),ball(x-r*.4,y,6+r*.5,r*.18,cream())) for x,y,r,c in((-3,2,5,'#ff5a5a'),(4,-3,3.6,'#ff9a4a'),(3.6,5,2.6,'#ff5a5a'))]
def flowers(): [ (ring(5,1.9,lambda a_,b_,a,i:ball(x+a_,y+b_,3,1.35,mat(c),(1,1,.5))),ball(x,y,3.6,1.1,mat('#fff0a0'))) for x,y,c in((-5,3,'#ff9ad0'),(4,5,'#ffffff'),(2,-5,'#9ab8ff'),(-4,-4,'#ffd24a'))]
def bush(): clump(-3,1,2,6.5,G1,3,8); clump(5,-3,2,5,G1[1:],5,7)
def palm():
    for i in range(8): a=i*.785+.1; tube([(0,0,12),(math.cos(a)*9,math.sin(a)*9,14),(math.cos(a+.15)*17,math.sin(a+.15)*17,7)],2.5,mat('#3dba5e' if i%2 else '#6fdc6c',0,.5),.2)
    ring(3,2.4,lambda x,y,a,i:ball(x,y,13,2.1,mat('#8a5630')))
def shell(): ball(-3,0,1,3.6,mat('#ffc7a8'),(1.1,1,.5)); ring(5,3.6,lambda x,y,a,i:ball(5+x*.8,4+y*.8,1,1.5,mat('#ff8a5c'),(1.6,.7,.5),(0,0,D(a)))); ball(5,4,1.4,1.7,mat('#ff8a5c'),(1,1,.5))
def dish(): cyl(0,0,3,6,5,mat('#8d9bb8',.6),1); ball(1,1,7,7.5,cream(),(1,1,.35)); tor(1,1,9,6.8,.7,steel()); tube([(1,1,8),(4,4,14)],.7,gun()); ball(4,4,14,1.4,glow('#ff6a6a',3))
for n,f in(('barrels',barrel_prop),('scrap',scrap),('crystals',crystals),('shroom',shroom),('flowers',flowers),('bush',bush),('shell',shell),('dish',dish)): reg('p_'+n,14,f,2.5,False)
reg('p_palm',20,palm,2.5,False)
def planet():
    ball(0,0,0,60,mat('#8a5cff',0,.7,0,0,1.1)); tor(0,0,0,78,3.2,mat('#ffc7f0',0,.5,.15),(64,18,0)); tor(0,0,0,86,2,mat('#9ad8ff',0,.5,.15),(64,18,0))
reg('planet',90,planet,1.6,False)
def shell_m(): ball(0,0,0,4.2,mat('#3b3f4e',.6),(1.2,1,1)); tor(0,0,0,4,.8,mat('#ff6a3c'),(0,90,0))
reg('shot_mortar',7,shell_m); reg('shot_sam',9,lambda:missile(0,0,0,9,2,cream(),mat('#ff4d5e'))); reg('shot_titan',13,lambda:missile(0,0,0,14,3.2,cream(),mat('#ff4d5e')))
