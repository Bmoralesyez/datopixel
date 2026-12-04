from scenes_base import *
WATER=(0.2,0.55,0.9); PH=(0.75,0.75,0.8); CA=(0.8,0.15,0.15); SKIN=(0.85,0.65,0.5)

def pool(R,top=3.2,bot=-3.8):
    c=(top+bot)/2; h=(top-bot)/2
    box(R,(0,c,-0.5),(2.6,h,0.2),WATER)
    for x in (-1.3,0.0,1.3):
        for k in range(14):
            ball(R,(x,bot+0.2+k*(top-bot-0.3)/13,-0.25),0.07,(0.95,0.95,0.95) if k%2 else (0.9,0.3,0.3))
    box(R,(0,top+0.15,-0.2),(2.7,0.12,0.3),(0.6,0.6,0.62))

def swimmer(R,x,y,col,phase=0.0,fast=0.0,glide=False):
    box(R,(x,y-0.45,0),(0.28,0.5,0.14),col)
    ball(R,(x,y+0.2,0.05),0.2,col)
    ball(R,(x,y+0.18,0.2),0.12,SKIN)
    if glide:
        for s in (-1,1): box(R,(x+s*0.12,y+0.85,0.05),(0.07,0.55,0.07),SKIN)
    else:
        a=math.sin(phase*fast)
        for s in (-1,1):
            ph=a*s
            box(R,(x+s*(0.35+0.15*ph),y+0.1+0.45*abs(ph),0.05),(0.07,0.38,0.07),SKIN)
    for s in (-1,1): box(R,(x+s*0.1,y-1.05,0),(0.07,0.3,0.06),SKIN)

def pad(R,y=3.0,light=0.0):
    box(R,(0,y,0.15),(2.5,0.12,0.12),(0.95,0.8,0.1),em=(0.1+0.5*light,0.08+0.4*light,0.0))

def scene1(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((15,25,60),(40,70,120))
    pool(R); pad(R)
    f=sstep(0,9,t)
    swimmer(R,-0.65,lerp(-2.6,1.2,f),PH,t,9)
    swimmer(R,0.65,lerp(-2.4,1.3,f),CA,t,9)
    g=sstep(5,8,t)
    if g>0:
        hazy(R,(0,3.6,0.5),2.0*g,(255,210,80),0.7*g)
        ball(R,(0,3.7,0.6),0.45*g,(1,0.8,0.2),em=(1,0.7,0.1))
    return finish(R,bloom=0.18)

def scene2(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((15,25,60),(40,70,120))
    pool(R); pad(R,3.0)
    box(R,(0,-3.85,-0.2),(2.7,0.12,0.3),(0.6,0.6,0.62))
    f=sstep(0,9,t)
    swimmer(R,-0.65,lerp(-3.0,0.2,f),PH,t,9)
    swimmer(R,0.65,lerp(-2.4,1.0,f),CA,t,9)
    hazy(R,(0.65,lerp(-2.4,1.0,f)+1.0,0.5),0.5,(255,80,60),0.6)
    return finish(R,bloom=0.1)

def scene3(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((15,25,60),(40,70,120))
    pool(R); pad(R)
    f=sstep(0,8,t)
    swimmer(R,-0.65,lerp(0.0,1.65,f),PH,t,26)
    swimmer(R,0.65,lerp(0.6,1.7,f),CA,t,0,glide=True)
    return finish(R,bloom=0.1)

def scene4(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((15,25,60),(40,70,120))
    box(R,(0,0,0),(2.3,1.6,0.3),(0.95,0.8,0.1),em=(0.2,0.15,0.0))
    for k in range(6):
        on=(t*2+k)%6<3
        ball(R,(-1.7+k*0.68,1.3,0.4),0.14,(0.2,1,0.4) if on else (0.2,0.3,0.25),em=(0.1,0.8,0.3) if on else None)
    f=sstep(1,5,t)
    box(R,(-0.9,lerp(-2.8,-1.0,f),0.4),(0.45,0.6,0.2),SKIN)
    box(R,(0.9,lerp(-2.8,-1.05,f*0.9),0.4),(0.45,0.6,0.2),SKIN)
    if t>5: hazy(R,(0,0,0.8),3.0*sstep(5,5.5,t),(120,255,160),0.5*(1-sstep(7,9,t)))
    return finish(R,bloom=0.15)

def scene5(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((14,12,30),(40,30,60))
    ball(R,(0,0,-1.9),1.9,(0.85,0.85,0.9))
    ball(R,(0,2.3,0.3),0.28,(0.8,0.8,0.85))
    for k in range(12):
        a=k*math.pi/6; ball(R,(math.sin(a)*1.6,math.cos(a)*1.6,0.1),0.08,(0.2,0.2,0.25))
    a=sstep(0,9,t)*math.pi*2*0.95
    for j in range(1,8):
        ball(R,(math.sin(a)*j*0.2,math.cos(a)*j*0.2,0.25),0.09,(1,0.3,0.2),em=(0.8,0.2,0.1))
    ball(R,(0,0,0.3),0.14,(1,1,1))
    th=2*math.pi*0.95
    for j in range(12):
        ball(R,(math.sin(th)*(1.0+j*0.07),math.cos(th)*(1.0+j*0.07),0.3),0.07,(1,0.9,0.2),em=(0.9,0.7,0.1))
    return finish(R,bloom=0.15)

def scene6(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((15,25,60),(40,70,120))
    box(R,(0,0.3,0),(2.4,1.2,0.3),(0.95,0.8,0.1),em=(0.1,0.08,0.0))
    box(R,(-1.0,-1.0,0.4),(0.45,0.8,0.2),SKIN)
    box(R,(1.0,-1.5,0.4),(0.45,0.8,0.2),SKIN)
    hazy(R,(-1.0,-0.2,0.8),1.0*(0.5+0.5*math.sin(t*5)),(120,255,160),0.6)
    for k in range(6): box(R,(1.0,-0.55-k*0.06,0.8),(0.35,0.008,0.01),(1,0.2,0.2),em=(0.6,0.1,0.1)) if k==0 else None
    box(R,(1.0,-0.45,0.8),(0.4,0.02,0.02),(1,0.3,0.3),em=(0.8,0.1,0.1)); box(R,(1.0,-0.7,0.8),(0.4,0.02,0.02),(1,0.3,0.3),em=(0.8,0.1,0.1))
    # camara de video
    f=sstep(0,3,t)
    box(R,(0,3.4-0.3*f,0.5),(0.9,0.5,0.5),(0.2,0.2,0.25))
    cyl(R,(0,2.7-0.3*f,0.5),0.35,0.5,(0.1,0.1,0.15))
    hazy(R,(0,2.2,0.9),1.0*(0.5+0.5*math.sin(t*4)),(255,255,255),0.4)
    return finish(R,bloom=0.12)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
