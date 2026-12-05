from scenes_base import *
import random
GOLD=(1.0,0.8,0.2); SKIN=(0.88,0.7,0.58); WS=-1.5  # nivel del agua
RED=(0.9,0.15,0.15)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def pool(R,t=0.0):
    box(R,(0,(WS-5.5)/2,-0.4),(3.4,(WS+5.5)/2*-1*-1*0+ (5.5+WS)/-2*-1 if False else abs(WS+5.5)/2,0.05),(0.1,0.35,0.7))
    box(R,(0,WS,-0.3),(3.4,0.03,0.05),(0.7,0.9,1.0))
    # plataforma 10 m
    box(R,(-2.2,WS+4.4,0.0),(0.9,0.08,0.3),(0.7,0.7,0.75)); box(R,(-2.9,(WS+WS+4.4)/2,0.0),(0.1,2.2,0.3),(0.5,0.5,0.55))
def diver(R,x,y,ang,col=RED,s=1.0,tuck=0.0):
    M=rotmat((0,0,1),ang); c=np.array([x,y,0.0])
    def P(dx,dy): v=M@np.array([dx,dy,0.0]); return tuple(c+v)
    L=0.28*(1-0.55*tuck)
    box(R,P(0,0),(0.1*s,0.28*s*(1-0.4*tuck),0.08*s),col,M=M)
    ball(R,P(0,0.42*s*(1-0.3*tuck)),0.13*s,SKIN)
    for sx in (-1,1): box(R,P(sx*0.05*s,-0.52*s*(1-0.5*tuck)),(0.045*s,0.25*s*(1-0.4*tuck),0.05*s),(0.95,0.95,0.95),M=M)
    for sx in (-1,1): box(R,P(sx*0.12*s,0.1*s),(0.035*s,0.22*s,0.04*s),col,M=M)
def drops(R,x,t0,t,n=14,h=1.6,col=(255,255,255),a=0.85,spread=0.5):
    if t<t0: return
    rnd=random.Random(2)
    for i in range(n):
        u=(t-t0)*0.9; vx=rnd.uniform(-spread,spread); vy=rnd.uniform(0.5,1.0)*h
        yy=WS+vy*u*2-3.0*u*u*0.9
        if yy>WS and u<1.3: hazy(R,(x+vx*u*2,yy,0.3),0.14,col,a*(1-u/1.3))
def scene1(t):
    lg(); CAM(); R=sky((120,180,235),(200,225,245),seed=1); pool(R)
    u=sstep(1.0,6.0,t)
    x=lerp(-2.2,-0.2,u) ; y=lerp(WS+4.8,WS-0.1,u*u*0.8+u*0.2*u)
    ang=u*12.5  # giros
    if t<1.0: diver(R,-2.2,WS+4.8,0)
    elif t<6.0: diver(R,x,y,ang,tuck=sstep(0.15,0.4,u)*(1-sstep(0.7,0.9,u)))
    else:
        diver(R,-0.2,WS-0.9-0.5*sstep(6,8,t),0.0); hazy(R,(-0.2,WS,0.3),0.5,(255,255,255),0.3*(1-sstep(6,8,t)))
    # medalla de oro
    a=sstep(7,9,t); ball(R,(2.0,3.2,0.3),0.35*a,GOLD,em=(0.5,0.4,0.0)); 
    return finish(R,bloom=0.08)
def scene2(t):
    lg(); CAM(); R=sky((20,28,60),(50,60,110),seed=4)
    # siete jueces con paletas doradas
    for i in range(7):
        x=-2.4+i*0.8; lit=sstep(0.6+i*0.25,1.0+i*0.25,t)
        box(R,(x,0.0,0.0),(0.12,0.4,0.05),(0.4,0.3,0.15)); box(R,(x,0.7,0.1),(0.3,0.3,0.03),(1.0*lit+0.3*(1-lit),0.8*lit+0.3*(1-lit),0.2*lit+0.35*(1-lit)))
        if lit>0.5: hazy(R,(x,0.7,0.3),0.9,(255,210,70),0.5*lit)
    # tres bloques (saltos): 2.o y 4.o con 7 dieces; ultimo con 6
    for k,(x,n) in enumerate(((-1.6,7),(0.0,7),(1.6,6))):
        a=sstep(4+k*1.4,5+k*1.4,t)
        for j in range(n): box(R,(x-0.45+0.15*j,-2.4,0.1),(0.05,0.35*a,0.04),GOLD)
    return finish(R,bloom=0.12)
def scene3(t):
    lg(); CAM(); R=sky((120,180,235),(200,225,245),seed=1); pool(R)
    u=sstep(0.5,4.0,t); y=lerp(WS+4.4,WS-0.3,u)
    if u<1.0: diver(R,-0.2,y+0.7,math.pi,col=RED)  # entra de cabeza (180 grados)
    else:
        diver(R,-0.2,WS-1.0-0.4*sstep(4,7,t),math.pi)
    if t>4.0:
        for k in range(3):
            r=((t-4.0)*1.2+k*0.5)%1.5
            hazy(R,(-0.2,WS,0.3),0.4+r*0.9,(255,255,255),0.3*(1-r/1.5))
        drops(R,-0.2,4.0,t,n=5,h=0.5,spread=0.2)
    # lineas de sonido: papel rasgandose
    for i in range(6):
        a=sstep(4.5,5.2,t)*(0.6+0.4*math.sin(t*14+i))
        box(R,(1.2+0.15*i,WS+1.0+0.12*i,0.2),(0.18,0.015,0.01),(0.95,0.95,0.95),M=rotmat((0,0,1),0.3)) if a>0.5 else None
    return finish(R,bloom=0.08)
def hinged(R,x,y,bend,col=(0.9,0.5,0.15)):
    # dos segmentos articulados
    a=0.0; b=bend
    box(R,(x,y+0.6,0.2),(0.09,0.6,0.09),col)
    M=rotmat((0,0,1),-b)
    c=np.array([x,y-0.0,0.2]); seg=M@np.array([0.0,-0.6,0.0])
    box(R,tuple(c+seg),(0.09,0.6,0.09),col,M=M)
    ball(R,(x,y,0.2),0.1,(0.9,0.9,0.95))
def scene4(t):
    lg(); CAM(); R=sky((20,28,60),(50,60,110),seed=4)
    box(R,(0,-2.4,-0.3),(1.8,2.6,0.05),(0.1,0.35,0.7)); box(R,(0,0.2,-0.3),(1.8,0.03,0.05),(0.7,0.9,1.0))
    for sx in (-1,1): box(R,(sx*1.85,-1.2,0.0),(0.06,3.8,0.2),(0.8,0.85,0.95))
    u=sstep(0.8,4.0,t); y=lerp(3.8,0.0,u)
    bend=sstep(4.2,7,t)*1.1
    hinged(R,0.0,y-1.2*sstep(4.2,8,t)*1.0 if t>4.0 else y,bend if t>4.0 else 0.0)
    if t>3.9: drops(R,0.0,3.9,t,n=10,h=1.0,spread=0.4)
    return finish(R,bloom=0.08)
def scene5(t):
    lg(); CAM(); R=sky((20,28,60),(50,60,110),seed=4)
    box(R,(0,-2.4,-0.3),(3.0,2.6,0.05),(0.1,0.35,0.7)); box(R,(0,0.2,-0.3),(3.0,0.03,0.05),(0.7,0.9,1.0))
    d=sstep(0.5,3.0,t); b=sstep(3.0,7.0,t)
    y=lerp(0.4,-2.6,d)
    # cuerpo que se dobla abajo
    hinged(R,0.0,y,b*1.0)
    # cavidad de aire: halo claro detras
    hazy(R,(0.0-0.5*b,y+0.7,0.0),2.8*b+0.01,(220,240,255),0.55*b)
    for k in range(10):
        u=(t*0.5+k*0.1)%1.0
        if b>0.3: ball(R,(-0.6*b+0.35*math.sin(k),y+0.5+u*3.0,0.3),0.07,(0.85,0.95,1.0))
    return finish(R,bloom=0.08)
def scene6(t):
    lg(); CAM(); R=sky((120,180,235),(200,225,245),seed=1)
    for sx in (-1.5,1.5):
        box(R,(sx,-2.4,-0.3),(1.3,2.6,0.05),(0.1,0.35,0.7)); box(R,(sx,0.2,-0.3),(1.3,0.03,0.05),(0.7,0.9,1.0))
    # izquierda: chorros altos; derecha: cavidad, sin chorros
    u=sstep(0.5,3.0,t)
    drops(R,-1.5,2.8,t,n=26,h=2.3,spread=0.9)
    drops(R,-1.5,2.9,t,n=14,h=1.6,spread=0.5)
    c=sstep(2.8,5,t)
    hazy(R,(1.5,-1.0,0.0),2.4*c+0.01,(220,240,255),0.5*c)
    for sx,lab in ((-1.5,0),(1.5,1)):
        y=lerp(2.6,0.0,u) if t<2.8 else -0.7-0.6*sstep(2.8,6,t)
        diver(R,sx,y,math.pi if t<2.8 else math.pi, col=(0.9,0.15,0.15) if lab==0 else (0.15,0.7,0.3),s=0.9)
    return finish(R,bloom=0.08)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
