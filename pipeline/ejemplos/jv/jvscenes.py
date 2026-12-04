from scenes_base import *
GRASS=(0.3,0.6,0.25); SKIN=(0.85,0.65,0.5); STEEL=(0.75,0.78,0.85); GOLD=(1.0,0.8,0.2)
G=-2.6  # nivel del suelo
K=0.62
CAMS=lambda: set_cam((0,-1.2,6.8),(0,-1.2,0))

def field(R):
    box(R,(0,G-1.0,0),(6,1.0,2.0),GRASS)
    box(R,(0,G+0.02,0.9),(6,0.03,0.02),(0.95,0.95,0.95))

def athlete(R,x,arm=0.0,col=(0.2,0.4,0.85)):
    x=x*K
    box(R,(x,G+0.8,0),(0.3,0.5,0.2),col)
    ball(R,(x,G+1.55,0),0.22,SKIN)
    for s in (-1,1): box(R,(x+s*0.1,G+0.1,0),(0.08,0.35,0.08),(0.2,0.2,0.3))
    box(R,(x+0.45*math.cos(arm),G+1.1+0.45*math.sin(arm),0.1),(0.07,0.4,0.07),SKIN,M=rotmat((0,0,1),arm-math.pi/2))

def jav(R,x,y,ang,col=STEEL,L=1.1,cg=0.0,mark=True,sc=True):
    if sc: x=x*K
    M=rotmat((0,0,1),ang)
    box(R,(x,y,0.15),(L,0.045,0.045),col,M=M)
    tx=x+math.cos(ang)*L; ty=y+math.sin(ang)*L
    ball(R,(tx,ty,0.15),0.09,(0.9,0.9,0.95))
    if mark:
        cx=x+math.cos(ang)*cg; cy=y+math.sin(ang)*cg
        ball(R,(cx,cy,0.3),0.1,GOLD,em=(0.8,0.5,0.0))

def flight(f,x0,y0,vx,vy,g=2.4):
    # f en [0,1]: posicion y angulo de una parabola
    t=f*2*vy/g
    x=x0+vx*t; y=y0+vy*t-0.5*g*t*t
    ang=math.atan2(vy-g*t,vx)
    return x,y,ang

def marker(R,x,glow=1.0):
    x=x*K
    box(R,(x,G+0.6,0.3),(0.04,0.6,0.04),(0.9,0.9,0.9))
    box(R,(x+0.18,G+1.0,0.3),(0.2,0.12,0.02),(1,0.3,0.3),em=(0.5,0.1,0.1))
    hazy(R,(x,G+0.7,0.6),0.9*glow,(255,220,90),0.5*glow)

def scene1(t):
    lg(); CAMS(); R=sky((70,120,200),(230,210,170),seed=7)
    field(R); marker(R,1.6)
    f=sstep(1.0,8.0,t)
    athlete(R,-2.0,arm=lerp(2.4,0.3,sstep(0.5,1.5,t)))
    if t<1.0: jav(R,-1.7,G+1.3,0.6)
    else:
        x,y,a=flight(f,-1.7,G+1.3,2.0*1.9,1.3*1.9)
        # escalar para que caiga mas alla del marcador
        jav(R,min(x,2.1),max(y,G+0.05),a)
    return finish(R,bloom=0.12)

def scene2(t):
    lg(); CAMS(); R=sky((70,120,200),(230,210,170),seed=7)
    field(R); marker(R,0.2)
    athlete(R,-2.2,arm=0.3)
    jav(R,1.2,G+0.5,-0.9,STEEL,1.0,mark=False)
    hazy(R,(2.0*K,G+0.6,0.6),1.4*(0.6+0.4*math.sin(t*3)),(255,220,90),0.55)
    return finish(R,bloom=0.15)

def scene3(t):
    lg(); CAMS(); R=sky((70,120,200),(230,210,170),seed=7)
    field(R)
    jav(R,-0.9,G+0.12,0.03,STEEL,1.2,mark=False)
    for k,(x,c) in enumerate(((1.7,(1,0.2,0.2)),(2.4,(0.95,0.95,0.95)))):
        x=x*K; box(R,(x,G+0.8,0),(0.22,0.4,0.16),(0.2,0.2,0.25)); ball(R,(x,G+1.4,0),0.18,SKIN)
        up=(int(t*1.5+k)%2==0)
        box(R,(x-0.3,G+(1.5 if up else 1.0),0.1),(0.28,0.18,0.02),c)
    return finish(R,bloom=0.1)

def scene4(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((14,12,30),(40,30,60))
    cg=lerp(0.0,0.35,sstep(2,6,t))
    jav(R,-1.0,0.2,0.0,STEEL,1.5,cg=0.0+0.0,mark=False)
    cx=-1.0+0.25+ cg
    ball(R,(cx,0.2,0.3),0.14,GOLD,em=(0.9,0.6,0.0))
    hazy(R,(cx,0.2,0.5),0.7,(255,210,80),0.5)
    box(R,(0.0,-1.2,0),(1.8,0.02,0.02),(0.8,0.8,0.9))
    for k in range(4): box(R,(-1.8+k*0.6,-1.2,0),(0.02,0.12,0.02),(0.8,0.8,0.9))
    return finish(R,bloom=0.12)

def scene5(t):
    lg(); CAMS(); R=sky((70,120,200),(230,210,170),seed=7)
    field(R)
    athlete(R,-2.3,arm=0.3)
    f=sstep(0.5,7.5,t)
    x,y,a=flight(f,-2.0,G+1.2,2.6,1.5,2.4)
    jav(R,x,max(y,G+0.05),a,(0.75,0.78,0.85),0.9)
    x2,y2,a2=flight(f,-2.0,G+1.2,2.1,1.5,2.4)
    jav(R,x2,max(y2,G+0.05),a2-0.15*f,(1.0,0.8,0.2),0.9,mark=False)
    return finish(R,bloom=0.1)

def scene6(t):
    lg(); CAMS(); R=sky((70,120,200),(230,210,170),seed=7)
    field(R)
    f=sstep(0.5,2.5,t)
    marker(R,lerp(-0.2,1.5,f),1.0)
    hazy(R,(1.5*K,G+0.9,0.4),0.5,(180,180,200),0.6)
    athlete(R,-1.4,arm=1.9)
    jav(R,-1.7,G+2.1,0.0,(1,0.8,0.2),0.9,mark=False)
    return finish(R,bloom=0.12)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
