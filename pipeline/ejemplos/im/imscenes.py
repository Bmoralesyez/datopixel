from scenes_base import *
GRASS=(0.2,0.55,0.25); WHITE=(0.95,0.95,0.97); BALL=(0.85,0.95,0.2); SKIN=(0.88,0.7,0.58); GOLD=(1.0,0.8,0.2); RED=(0.85,0.15,0.15)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def court(R,y=-3.0):
    box(R,(0,y-0.3,-0.3),(3.4,0.3,0.6),GRASS); box(R,(0,y,0.0),(3.2,0.02,0.05),WHITE)
    box(R,(0,y+0.5,0.0),(0.04,0.5,0.04),WHITE); box(R,(0,y+0.85,0.0),(0.04,0.01,0.04),WHITE)
    box(R,(0,y+0.7,0.1),(0.03,0.32,0.03),WHITE); box(R,(0,y+0.55,0.1),(0.04,0.2,0.02),(0.9,0.9,0.9))
def player(R,x,y,swing,col,s=1.0,face=1):
    box(R,(x,y+0.8*s,0.2),(0.14*s,0.38*s,0.1*s),col); ball(R,(x,y+1.4*s,0.2),0.16*s,SKIN)
    for sx in (-0.07,0.07): box(R,(x+sx*s,y+0.2*s,0.2),(0.05*s,0.35*s,0.05*s),(0.95,0.95,0.95))
    M=rotmat((0,0,1),face*(0.9-1.6*swing)); box(R,(x+face*0.35*s,y+1.0*s,0.3),(0.04*s,0.35*s,0.04*s),(0.3,0.3,0.3),M=M)
def scene1(t):
    lg(); CAM(); R=sky((120,170,230),(200,225,245),seed=1); court(R)
    ph=t*3.0; ball(R,(2.2*math.sin(ph),-1.5+1.2*abs(math.cos(ph)),0.3),0.14,BALL)
    player(R,-2.3,-3.0,0.5+0.5*math.sin(ph),(0.2,0.45,0.95),1.2,1); player(R,2.3,-3.0,0.5-0.5*math.sin(ph),(0.9,0.3,0.3),1.2,-1)
    # reloj: manecilla girando muy rapido
    ball(R,(0,2.6,0.0),0.9,(0.95,0.95,0.97)); a=t*2.5; box(R,(0.35*math.sin(a),2.6+0.35*math.cos(a),1.0),(0.05,0.35,0.03),(0.1,0.1,0.15),M=rotmat((0,0,1),-a))
    for k in range(3): 
        if t>1.5+k*2.5: box(R,(-0.7+k*0.7,1.3,0.2),(0.2,0.08,0.03),GOLD)
    return finish(R,bloom=0.08)
def scene2(t):  # sets como barras: cuatro cortas y una enorme
    lg(); CAM(); R=sky((20,28,60),(50,60,110),seed=4)
    box(R,(0,-3.0,0),(3.0,0.05,0.1),(0.7,0.7,0.8))
    hs=[0.9,0.9,1.0,1.0]
    for i,h in enumerate(hs):
        a=sstep(0.3+i*0.5,0.9+i*0.5,t); box(R,(-2.4+i*0.7,-3.0+0.5*h*a,0.1),(0.25,0.5*h*a+0.01,0.1),(0.5,0.6,0.8))
    a=sstep(3.0,8.0,t)
    box(R,(1.2,-3.0+0.5*6.0*a,0.1),(0.4,0.5*6.0*a+0.01,0.1),GOLD,em=(0.2,0.15,0.0)); box(R,(1.9,-3.0+0.5*5.8*a,0.1),(0.4,0.5*5.8*a+0.01,0.1),(0.9,0.4,0.35))
    return finish(R,bloom=0.1)
def scene3(t):  # un set mas largo que cualquier partido: dos barras horizontales
    lg(); CAM(); R=sky((20,28,60),(50,60,110),seed=5)
    p=sstep(0.5,2,t); box(R,(-2.9+0.28*p,1.2,0.1),(0.28*p+0.01,0.25,0.05),(0.5,0.6,0.8))
    p2=sstep(2.5,7.0,t); box(R,(-2.9+2.8*p2,-0.4,0.1),(2.8*p2+0.01,0.25,0.05),GOLD,em=(0.2,0.15,0.0))
    for i in range(8):
        a=sstep(2.5+i*0.5,3.0+i*0.5,t); ball(R,(-3.0+i*0.8,-1.5,0.3),0.12*a+0.001,(0.95,0.95,0.97))
    return finish(R,bloom=0.1)
def scene4(t):  # marcador que se apaga en 47-47
    lg(); CAM(); R=sky((20,28,60),(50,60,110),seed=6)
    box(R,(0,0.3,-0.2),(2.8,1.4,0.12),(0.08,0.08,0.12))
    off=sstep(5,6,t)
    cnt=int(min(1.0,t/5.0)*47)
    for k in range(10):
        on=1.0 if (k*5<cnt) else 0.15
        on*=(1-off*0.9)
        box(R,(-2.2+k*0.49,0.3,0.0),(0.17,0.9,0.05),(1.0*on+0.08,0.75*on+0.08,0.1))
    if off>0.5: 
        for i in range(2): box(R,(-0.3+i*0.6,2.3,0.4),(0.35,0.04,0.02),RED,M=rotmat((0,0,1),0.8 if i==0 else -0.8))
    return finish(R,bloom=0.1)
def scene5(t):  # oscuridad y aces
    lg(); CAM(); k=sstep(0,5,t); R=sky((int(120-90*k),int(170-130*k),int(230-150*k)),(int(200-130*k),int(225-170*k),int(245-140*k)),seed=7); court(R)
    ball(R,(-2.0,2.8-1.0*math.sin(min(1,t/6)*3.14),-0.5),0.7*(1-sstep(5,7,t)),(1.0,0.85,0.4),em=(0.6,0.4,0.0))
    if t>4: ball(R,(2.0,2.4,-0.5),0.6*sstep(4,6,t),(0.9,0.9,0.95),em=(0.3,0.3,0.35))
    for i in range(10):
        a=sstep(5.5+i*0.18,5.9+i*0.18,t); ball(R,(-2.8+i*0.28,-1.0,0.3),0.1*a+0.001,BALL)
    for i in range(10):
        a=sstep(6.0+i*0.18,6.4+i*0.18,t); ball(R,(0.4+i*0.28,-1.5,0.3),0.1*a+0.001,BALL)
    return finish(R,bloom=0.1)
def scene6(t):  # desempate a 12-12: dos pilares iguales y la pelota
    lg(); CAM(); R=sky((120,170,230),(200,225,245),seed=1); court(R)
    a=sstep(0.5,4,t)
    box(R,(-1.2,-3.0+0.5*2.4*a,0.1),(0.4,0.5*2.4*a+0.01,0.1),(0.2,0.45,0.95)); box(R,(1.2,-3.0+0.5*2.4*a,0.1),(0.4,0.5*2.4*a+0.01,0.1),(0.9,0.3,0.3))
    g=sstep(4.5,6.5,t); ball(R,(0,1.5,0.3),0.4*g+0.001,GOLD,em=(0.5,0.4,0.0))
    c=sstep(7,8.5,t); box(R,(0,-1.0,0.4),(0.9*c+0.001,0.07*c+0.001,0.03),RED,M=rotmat((0,0,1),0.0)) if False else None
    return finish(R,bloom=0.1)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
