from scenes_base import *
import random
GREEN=(0.4,1.0,0.45); GOLD=(1.0,0.8,0.2); SKIN=(0.88,0.7,0.58); WOOD=(0.45,0.3,0.18)
CAMF=lambda: set_cam((0,-1.0,9.6),(0,-1.0,0))
def room(R):
    box(R,(0,0,-0.6),(3.4,6,0.1),(0.16,0.17,0.24))
    box(R,(0,-3.6,0.0),(3.4,0.2,1.2),(0.25,0.22,0.2))
def particles(R,cx,cy,n,t,spread=0.8,col=(120,255,130),a=0.7,rise=1.2):
    rnd=random.Random(11)
    for i in range(n):
        ph=rnd.random(); x=cx+rnd.uniform(-spread,spread); y0=cy
        u=(t*0.35*rise+ph)%1.0
        hazy(R,(x+0.1*math.sin(t*2+i),y0+u*1.8,0.4),0.14,col,a*(1-u))
def book(R,x,y,col=(0.8,0.75,0.6),glow=1.0,s=1.0,tilt=0.0,t=0):
    M=rotmat((0,0,1),tilt)
    box(R,(x,y,0.0),(0.55*s,0.4*s,0.07*s),col,M=M,em=(0.05*glow,0.2*glow,0.05*glow))
    box(R,(x,y,0.09),(0.5*s,0.36*s,0.02*s),(0.95,0.93,0.85),M=M)
    hazy(R,(x,y,0.3),1.8*s,(110,255,120),0.35*glow*(0.7+0.3*math.sin(t*3)))
def person(R,x,y,body=(0.2,0.2,0.3),s=1.0,hair=(0.25,0.15,0.1),bun=False):
    box(R,(x,y,0),(0.38*s,0.65*s,0.2*s),body)
    ball(R,(x,y+0.95*s,0),0.3*s,SKIN)
    ball(R,(x,y+1.08*s,-0.05),0.3*s,hair)
    if bun: ball(R,(x,y+1.4*s,-0.05),0.17*s,hair)
    for sx in (-1,1): box(R,(x+sx*0.14*s,y-0.9*s,0),(0.1*s,0.3*s,0.1*s),(0.15,0.15,0.2))
def vial(R,x,y,t,s=1.0):
    box(R,(x,y,0.15),(0.08*s,0.16*s,0.08*s),(0.6,1.0,0.7),em=(0.15,0.5,0.2))
    hazy(R,(x,y,0.4),0.5*s,(110,255,120),0.5*(0.7+0.3*math.sin(t*4)))

def scene1(t):
    lg(); CAMF(); R=sky((10,14,28),(25,34,52),seed=9); room(R)
    box(R,(0,-1.4,0),(1.4,0.1,0.7),WOOD)
    for sx in (-1,1): box(R,(sx*1.2,-2.4,0),(0.08,1.0,0.08),WOOD)
    book(R,0,-1.15,t=t,s=1.5); particles(R,0,-1.0,26,t,1.0)
    a=sstep(2,4,t)
    person(R,-2.0,-1.6+0.0,(0.9,0.9,0.95),s=0.9)
    if a>0: box(R,(-1.2,-1.0+0.2*math.sin(t*2),0.2),(0.28,0.36,0.02),(0.98,0.98,0.95))
    return finish(R,bloom=0.18)

def scene2(t):
    lg(); CAMF(); R=sky((10,14,28),(25,34,52),seed=9); room(R)
    person(R,-0.8,-1.2,(0.12,0.12,0.16),s=1.3,bun=True)
    vial(R,-0.45,-1.5,t,1.6)  # bolsillo
    box(R,(1.6,-1.8,0),(0.9,0.6,0.6),WOOD); box(R,(1.6,-1.5,0.62),(0.8,0.03,0.04),(0.3,0.2,0.1))
    for k in range(3): vial(R,1.3+0.3*k,-1.6,t,1.4)
    particles(R,-0.45,-1.4,10,t,0.2); particles(R,1.6,-1.5,12,t,0.5)
    return finish(R,bloom=0.16)

def scene3(t):
    lg(); CAMF(); R=sky((10,14,28),(25,34,52),seed=9); room(R)
    pulse=0.7+0.3*math.sin(t*3)
    box(R,(-1.8,-1.5,0),(0.7,0.08,0.5),WOOD)
    for sx in (-1,1): box(R,(-1.8+sx*0.6,-2.1,0),(0.06,0.6,0.06),WOOD)
    hazy(R,(-1.8,-1.5,0.4),2.2,(110,255,120),0.35*pulse)
    # silla
    box(R,(0.2,-1.6,0),(0.4,0.07,0.4),WOOD)
    for sx in (-1,1): box(R,(0.2+sx*0.35,-2.1,0),(0.05,0.5,0.05),WOOD)
    box(R,(0.55,-1.1,0),(0.05,0.55,0.4),WOOD)
    hazy(R,(0.3,-1.4,0.4),2.0,(110,255,120),0.35*pulse)
    # libro de cocina rojo
    book(R,2.0,-1.35,col=(0.8,0.2,0.2),t=t,s=1.0)
    for x,y in ((-1.8,-1.0),(0.3,-0.9),(2.0,-0.9)): particles(R,x,y,8,t,0.4)
    return finish(R,bloom=0.18)

def scene4(t):
    lg(); CAMF(); R=sky((10,14,28),(25,34,52),seed=9); room(R)
    for r in range(3):
        box(R,(0,-2.2+r*1.7,0),(3.0,0.06,0.5),WOOD)
    for r in range(3):
        for c in range(3):
            x=-1.9+c*1.2; y=-1.7+r*1.7
            if (r+c)%2==0 or True:
                box(R,(x,y,0.05),(0.5,0.4,0.4),(0.5,0.52,0.58))
                box(R,(x,y+0.41,0.05),(0.52,0.03,0.42),(0.38,0.4,0.46))
                hazy(R,(x,y,0.5),1.0,(110,255,120),0.12+0.08*math.sin(t*2+r+c))
    return finish(R,bloom=0.12)

def scene5(t):
    lg(); CAMF(); R=sky((10,14,28),(25,34,52),seed=9); room(R)
    person(R,-1.5,-1.4,(0.95,0.95,1.0),s=1.4)
    for sx in (-1,1): box(R,(-1.5+sx*0.7,-1.6,0.1),(0.07,0.3,0.1),(0.95,0.95,1.0))
    box(R,(-1.5,-0.4,0.25),(0.4,0.14,0.05),(0.3,0.5,0.9))  # mascarilla/visor
    box(R,(0.9,-1.7,0),(1.1,0.1,0.6),WOOD)
    box(R,(0.9,-1.55,0.1),(0.45,0.35,0.01),(0.98,0.98,0.95))
    pen=lerp(-0.25,0.25,0.5+0.5*math.sin(t*4))
    box(R,(0.9+pen,-1.35,0.4),(0.02,0.18,0.02),GOLD,M=rotmat((0,0,1),0.6))
    box(R,(2.0,-1.1,0),(0.5,0.4,0.4),(0.5,0.52,0.58)); hazy(R,(2.0,-1.0,0.5),1.0,(110,255,120),0.2)
    return finish(R,bloom=0.12)

def scene6(t):
    lg(); set_cam((0,-0.8,10.5),(0,-0.8,0)); R=sky((10,14,28),(25,34,52),seed=9)
    rnd=random.Random(5); N=32
    order=list(range(N)); rnd.shuffle(order)
    # mitad se apaga en cada ciclo (1/2, 3/4, 7/8...)
    lvl=min(4,int(t/2.0)+ (1 if t>0.6 else 0))
    keep=N//(2**lvl) if lvl>0 else N
    for k,i in enumerate(order):
        r,c=divmod(i,8); x=-2.1+c*0.6; y=2.2-r*0.62
        alive=k<keep
        if alive: ball(R,(x,y,0),0.2,GREEN,em=(0.1,0.45,0.1)); hazy(R,(x,y,0.3),0.7,(110,255,120),0.25)
        else: ball(R,(x,y,0),0.16,(0.35,0.37,0.42))
    # reloj de arena
    f=0.5+0.5*math.sin(t*2)
    box(R,(0,-2.9,0),(0.5,0.05,0.2),WOOD); box(R,(0,-4.1,0),(0.5,0.05,0.2),WOOD)
    cone(R,(0,-3.25,0),0.45,0.35,(0.9,0.8,0.5),M=rotmat((1,0,0),math.pi))
    cone(R,(0,-3.75,0),0.45,0.35,(0.9,0.8,0.5))
    return finish(R,bloom=0.12)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
