from scenes_base import *
MAR=(0.94,0.92,0.86); SOIL=(0.45,0.3,0.18); CLAY=(0.5,0.45,0.5)

def tower(R,bx,by,L,s=1.0,col=MAR,floors=8):
    box(R,(bx+L*0.0,by-0.1,0),(1.0*s,0.1*s,0.9*s),(0.7,0.68,0.62))
    for i in range(floors):
        x=bx+L*i*0.42*s; y=by+0.35*s+i*0.62*s
        cyl(R,(x,y,0),0.62*s*(1-0.015*i),0.55*s,col)
        cyl(R,(x,y+0.28*s,0),0.66*s*(1-0.015*i),0.05*s,(0.8,0.78,0.72))
    xt=bx+L*floors*0.42*s; yt=by+0.35*s+floors*0.62*s
    cyl(R,(xt,yt,0),0.45*s,0.4*s,(0.85,0.8,0.7))
    cone(R,(xt,yt+0.4*s,0),0.35*s,0.35*s,(0.6,0.3,0.25))

def ground(R,y=-3.6):
    box(R,(0,y-0.3,0),(6,0.25,1.5),(0.35,0.55,0.25))
    box(R,(0,y-1.7,0),(6,1.15,1.5),SOIL)

def scene1(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((70,120,200),(230,210,170),seed=5)
    ground(R,-3.2)
    tower(R,-1.5,-3.0,0.35,1.0)
    return finish(R,bloom=0.12)

def scene2(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((70,120,200),(230,210,170),seed=5)
    box(R,(0,-3.5,0),(6,0.25,1.5),(0.35,0.55,0.25))
    box(R,(0,-4.4,0),(6,0.65,1.5),CLAY)
    box(R,(0,-5.5,0),(6,0.5,1.5),SOIL)
    sink=0.25*sstep(0,6,t)
    tower(R,-1.2,-3.1-sink*0.5,0.35+0.05*sstep(0,6,t),0.95)
    for i in range(10):
        ff=((t*0.4+i/10.0)%1.0)
        R.billboard((-2.0+i*0.45,-4.4-0.3*math.sin(i),0.8),0.14,(210,200,230),True,0.5*(0.5+0.5*math.sin(t*3+i)))
    return finish(R,bloom=0.1)

def scene3(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((70,120,200),(230,210,170),seed=5)
    ground(R,-3.2)
    tower(R,0.4,-3.0,0.35,0.95)
    n=int(10*sstep(0.5,5,t)); n2=int(6*sstep(6,9,t))
    for k in range(n+n2):
        row=k//5; col=k%5
        box(R,(-2.9+col*0.32,-3.35+row*0.2+0.1,0.3),(0.15,0.09,0.25),(0.55,0.58,0.65))
    return finish(R,bloom=0.1)

def scene4(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((14,12,30),(40,30,60))
    box(R,(0,-1.0,0),(5.0,1.6,0.8),SOIL)
    box(R,(0.6,0.2,0),(2.0,0.2,0.9),(0.7,0.68,0.62))
    box(R,(0.6,1.2,0),(0.9,0.8,0.7),MAR)
    for k in range(3):
        for i in range(10):
            a=i/9; x=-2.2+a*1.8; y=-1.4+k*0.45+a*0.9
            box(R,(x,y,0.82),(0.12,0.04,0.04),(0.2,0.2,0.25))
    for i in range(14):
        ff=((t*0.5+i/14.0)%1.0)
        ball(R,(-0.5-ff*3.8,-0.5+0.2*math.sin(i)-ff*0.3,0.9),0.12,(0.85,0.65,0.4))
    return finish(R,bloom=0.08)

def scene5(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((70,120,200),(230,210,170),seed=5)
    f=sstep(1,9,t)
    ground(R,-3.2)
    tower(R,-1.2,-3.0,lerp(0.35,0.30,f),0.95)
    for i in range(10):
        ff=((t*0.4+i/10.0)%1.0)
        ball(R,(-1.5-ff*1.5,-4.6+0.3*math.sin(i*2),1.0),0.13,(0.85,0.65,0.4))
    return finish(R,bloom=0.1)

def scene6(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((70,120,200),(230,210,170),seed=5)
    box(R,(0,-3.3,0),(6,0.25,1.5),(0.35,0.55,0.25)); box(R,(0,-4.6,0),(6,1.1,1.5),SOIL)
    tower(R,-2.0,-3.0,0.35,0.8,col=(0.6,0.6,0.62))
    tower(R,0.9,-3.0,lerp(0.35,0.30,sstep(0,4,t)),0.8)
    for k in range(18):
        hazy(R,(0.9,-3.0+k*0.38,0.9),0.1,(120,255,170),0.4+0.4*sstep(4,6,t))
    return finish(R,bloom=0.12)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
