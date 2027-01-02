from scenes_base import *
SIL=(0.8,0.82,0.9)

def coil(R,x,y,n=12,sp=0.18,r=0.9,col=SIL,sq=1.0):
    for i in range(n):
        cyl(R,(x,y+i*sp*sq,0),r,0.04,col)

def arcchain(R,x0,y0,x1,y1,f,h=1.2,n=12,col=SIL,r=0.24):
    for i in range(n):
        a=i/(n-1)
        # cuerpo del resorte: extremo trasero se mueve primero
        u=min(max(f*1.3-0.3*a,0),1)
        ux=lerp(x0,x1,u); uy=lerp(y0,y1,u)+h*4*u*(1-u)
        ball(R,(ux+0.0,uy+0.0+0.05*math.sin(i),0.1),r,col)

def scene1(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((12,14,34),(40,32,64))
    box(R,(-1.2,0.5,0),(1.6,0.15,0.6),(0.5,0.35,0.2))
    box(R,(-2.4,-1.3,-0.2),(0.15,3.5,0.3),(0.5,0.35,0.2))
    f=sstep(1,4,t)
    x=lerp(-1.6,1.4,f)
    y=lerp(0.9,-3.3,f*f)
    tilt=f*0.6
    coil(R,x,y,12,0.16*(1+0.3*f),0.7)
    box(R,(0,-4.2,0),(3.0,0.2,0.8),(0.3,0.3,0.4))
    return finish(R,bloom=0.12)

def scene2(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((6,16,40),(20,40,80))
    box(R,(0,-3.2,0),(3.0,0.7,0.6),(0.35,0.35,0.45))           # casco
    box(R,(0,-4.0,0.3),(3.2,0.15,0.5),(0.2,0.4,0.7))           # mar
    w=0.5+0.5*math.sin(t*2.0)
    coil(R,0,-2.4,9,0.2-0.08*w,0.6)
    box(R,(0,-2.4+9*(0.2-0.08*w)+0.3,0),(0.6,0.3,0.4),(0.9,0.7,0.2),em=(0.1,0.08,0.0))
    for k in range(4): hazy(R,(-2.5+k*1.6,1.6+0.4*math.sin(t+k),0.2),0.5,(200,230,255),0.2)
    return finish(R,bloom=0.12)

def scene3(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((12,14,34),(40,32,64))
    steps=[(-2.2,2.4),(-1.0,1.2),(0.2,0.0),(1.4,-1.2),(2.6,-2.4)]
    for (x,y) in steps: box(R,(x,y-0.25,0),(0.6,0.15,0.6),(0.5,0.4,0.6))
    T=(t*0.35)%1.0
    seg=min(int(T*4),3); f=T*4-seg
    (x0,y0),(x1,y1)=steps[seg],steps[seg+1]
    arcchain(R,x0,y0+0.3,x1,y1+0.3,sstep(0,1,f),1.6,18)
    return finish(R,bloom=0.12)

def scene4(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((14,12,34),(48,30,64))
    box(R,(0,-1.0,0),(1.6,1.2,0.2),(0.55,0.15,0.18))
    box(R,(0,-1.0,0.15),(1.4,1.0,0.05),(0.9,0.75,0.5))
    a=sstep(1,3,t)
    hazy(R,(0,-1.0,0.5),3.0*a,(255,230,140),0.35*a)
    ball(R,(-2.0,1.6,0),0.4,(0.9,0.7,0.55)); box(R,(-2.0,0.4,0),(0.4,0.6,0.3),(0.7,0.3,0.5))
    coil(R,1.6,0.6,8,0.16,0.5)
    for k in range(6): hazy(R,(0.3+0.4*k,2.6+0.3*math.sin(t*3+k),0.5),0.25,(255,240,160),0.7*a)
    return finish(R,bloom=0.14)

def scene5(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((10,14,34),(34,30,64))
    sold=int(100*sstep(0.5,8.5,t))
    for i in range(100):
        r,c=divmod(i,10)
        if i>=sold:
            cyl(R,(-2.0+c*0.44,2.8-r*0.4,0),0.17,0.05,SIL)
    box(R,(0,-3.2,0),(3.0,0.3,0.6),(0.5,0.35,0.2))
    # reloj: barra de 2 horas
    box(R,(0,-4.2,0),(2.4*sstep(0.5,8.5,t)+0.001,0.1,0.1),(1,0.8,0.3),em=(0.1,0.08,0.0))
    return finish(R,bloom=0.12)

def scene6(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((8,14,30),(28,30,60))
    n=int(250*sstep(0.5,8,t))
    for i in range(n):
        r,c=divmod(i,10)
        cyl(R,(-2.0+c*0.44,-3.9+r*0.3,0),0.17,0.05,SIL)
    hazy(R,(0,0,0.3),5.0,(120,160,255),0.15)
    return finish(R,bloom=0.14)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
