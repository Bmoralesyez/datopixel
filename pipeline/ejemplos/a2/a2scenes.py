from scenes_base import *
HULL=(0.85,0.85,0.88); GOLD=(0.9,0.7,0.2)

def ship(R,x,y,z=0,s=1.0,tilt=0.0):
    cyl(R,(x,y,z),0.5*s,1.3*s,HULL)
    cone(R,(x,y-1.1*s,z),0.5*s,0.9*s,(0.8,0.78,0.75))
    box(R,(x,y+1.0*s,z),(0.3*s,0.35*s,0.3*s),GOLD,em=(0.05,0.03,0.0))
    box(R,(x,y+1.5*s,z),(0.45*s,0.25*s,0.45*s),(0.7,0.7,0.75))

def earth(R,y,r,z=0):
    ball(R,(0,y,z),r,(0.2,0.45,0.85))
    hazy(R,(0,y,z-0.5),r*2.5,(90,160,255),0.18)

def scene1(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    earth(R,-5.0,3.4)
    f=sstep(0,10,t)
    ship(R,lerp(-1.6,-0.4,f),lerp(2.6,0.9,f),0,0.8)
    for i in range(14):
        a=i/13; x=-1.4+a*3.6; y=1.2-a*1.4+0.5*a*a*3.5
        hazy(R,(x,y,0.2),0.12,(255,220,120),0.8*(0.5+0.5*math.sin(t*4-i*0.6)))
    return finish(R,bloom=0.15)

def scene2(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((4,4,14),(14,10,30))
    ship(R,0,0.5,0,1.4)
    box(R,(0,-2.2,0),(2.0,0.7,0.2),(0.18,0.18,0.22))
    for i in range(8):
        on=(i==3 or i==6)
        c=(255,60,40) if on else (50,50,60)
        a=0.9*(0.5+0.5*math.sin(t*5)) if on else 0.25
        hazy(R,(-1.5+i*0.43,-2.2,0.3),0.28,c,a)
    return finish(R,bloom=0.12)

def scene3(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    set_light((0.9,0.1,0.4),0.35,0.9)
    earth(R,-1.8,2.6)
    set_light((0.4,0.8,0.5),0.45,0.75)
    f=sstep(0.5,5,t)
    ship(R,0,lerp(3.0,2.4,f),0.6,0.7)
    for k in range(18):
        y=-4.3+k*0.5
        hazy(R,(0.0,y,1.4),0.11,(120,255,170),0.35+0.5*sstep(2,6,t)*(0.5+0.5*math.sin(t*3+k*0.4)))
    return finish(R,bloom=0.15)

def scene4(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((14,12,30),(40,30,60))
    box(R,(0,-2.6,0),(3.2,0.3,0.6),(0.2,0.2,0.26))
    astronaut(R,(-1.9,-0.9,0),1.1,arm_up=0.5+0.5*math.sin(t*1.5)*0.5)
    astronaut(R,(0.0,-0.9,0),1.1,arm_up=0.0)
    astronaut(R,(1.9,-0.9,0),1.1,arm_up=0.0)
    hazy(R,(0.0,1.8,0.5),1.0,(255,230,120),0.9)
    ball(R,(0.0,1.8,0.3),0.28,(1,0.9,0.4),em=(1,0.8,0.2))
    ball(R,(2.35,-0.8,0.4),0.16,(1,0.9,0.5),em=(0.6,0.5,0.1))
    hazy(R,(2.35,-0.8,0.6),0.45,(255,220,100),0.8*(1 if int(t*2)%2==0 else 0.2))
    return finish(R,bloom=0.18)

def scene5(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    box(R,(0,0.4,0),(0.9,0.6,0.6),(0.85,0.7,0.3))
    cyl(R,(0,-0.5,0),0.75,0.5,(0.75,0.75,0.8))
    cone(R,(0,-1.3,0),0.35,0.5,(0.3,0.3,0.35))
    on=sstep(1.0,1.5,t)*(1-sstep(8.0,8.5,t))
    for i in range(12):
        ff=((t*1.5+i/12.0)%1.0)
        hazy(R,(0.0+0.1*math.sin(i*3),-1.7-ff*1.8,0.3),0.5*(1-ff*0.5)+0.2,(255,200,100),0.8*(1-ff)*on)
    hazy(R,(0,-1.7,0.4),1.4,(255,170,70),0.45*on)
    for k in range(14):
        lit=(t>1.0+k*0.5)
        a=-math.pi/2+(k-6.5)*0.2
        ball(R,(math.sin(a+math.pi/2*0)*0,0,0),0.0,(0,0,0)) if False else None
        x=-3.0+k*0.46
        ball(R,(x,2.8,0),0.15,(1,0.8,0.3) if lit else (0.2,0.2,0.25),em=(0.9,0.6,0.1) if lit else None)
    return finish(R,bloom=0.18)

def scene6(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    earth(R,-5.2,3.6)
    hazy(R,(0,-1.7,0.2),7.4,(110,190,255),0.22)
    for s in (-1,1):
        for k in range(14):
            a=k/13
            x=s*(0.2+a*1.6); y=2.8-a*3.3
            hazy(R,(x,y,0.2),0.13,(255,90,90) if s<0 else (255,200,60),0.8)
    f=sstep(1,8,t)
    ship(R,0,lerp(3.2,0.0,f),0.2,0.55)
    for k in range(10):
        a=k/9; y=3.2-a*3.3*f
        hazy(R,(0,y,0.1),0.1,(120,255,170),0.7)
    return finish(R,bloom=0.15)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
