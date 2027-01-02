from scenes_base import *
RED=(0.75,0.1,0.12)

def cball(R,x,y,r=1.0,rough=False,z=0.0):
    ball(R,(x,y,z),r,RED if not rough else (0.45,0.12,0.1))
    for i in range(14):
        a=-0.9+i*0.14
        ball(R,(x+r*0.98*math.sin(a*1.0+0.1),y+r*0.98*math.sin(a*1.0)*0.0+r*0.35*math.sin(i*0.9),z+r*math.cos(a)),0.05*r,(0.95,0.9,0.8))

def flow(R,x0,x1,y,t,col,n=14,jit=0.0,speed=1.5,off=0.0):
    for i in range(n):
        f=((t*speed*0.4+i/n)%1.0)
        x=lerp(x0,x1,f)
        yy=y+off*math.sin(f*math.pi)+jit*math.sin(f*40+i*2.0+t*8)
        hazy(R,(x,yy,0.6),0.22,col,0.95)

def scene1(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((12,30,50),(50,70,60))
    box(R,(0,-4.2,0),(3.2,0.3,0.8),(0.3,0.5,0.25))
    f=sstep(0,9,t)
    for k in range(20):
        a=k/19
        hazy(R,(lerp(-2.4,2.4,a),lerp(3.2,-3.0,a)+0.0,0.2),0.12,(255,240,160),0.4)
        hazy(R,(lerp(-1.0,1.0,a)+1.4*math.sin(a*3.0),lerp(3.2,-3.0,a),0.2),0.12,(255,240,160),0.6)
    a=f
    cball(R,lerp(-1.0,1.0,a)+1.4*math.sin(a*3.0),lerp(3.2,-3.0,a),0.45)
    return finish(R,bloom=0.12)

def scene2(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((8,14,34),(26,30,60))
    cball(R,0,0,1.5)
    flow(R,-3.0,3.0,1.9,t,(150,220,255),12,0.0,1.6,0.3)   # liso (laminar) arriba
    flow(R,-3.0,3.0,-1.9,t,(255,200,120),12,0.25,1.6,-0.3) # turbulento abajo
    return finish(R,bloom=0.14)

def scene3(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((8,14,34),(26,30,60))
    cball(R,0,0,1.3)
    # arriba: se despega pronto (linea sube); abajo: pegado mas tiempo
    for i in range(12):
        f=((t*0.6+i/12.0)%1.0)
        x=lerp(-3.0,3.0,f)
        yt=1.7+ (0.0 if x<0 else 0.9*(x/3.0))
        yb=-1.7+ (0.0 if x<1.2 else -0.15*(x-1.2))
        if x>-0.5: yb= -1.7 + 0.35*math.sin(min(max(x+1,0),3)/3*math.pi) - 0.0
        hazy(R,(x,yt,0.6),0.22,(150,220,255),0.95)
        hazy(R,(x,-1.6+0.2*math.sin(x),0.6),0.22,(255,200,120),0.95)
    hazy(R,(2.2,-0.3,0.5),1.4,(255,120,80),0.2+0.15*math.sin(t*3))
    return finish(R,bloom=0.14)

def scene4(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((12,30,50),(50,70,60))
    box(R,(0,0,-0.3),(1.0,4.8,0.1),(0.72,0.6,0.38))     # cancha vertical
    f=sstep(0.5,8,t)
    y=lerp(4.4,-3.6,f); x=0.9*math.sin(f*math.pi*0.8)
    cball(R,x,y,0.3)
    for k in range(10):
        a=k/9; hazy(R,(0.9*math.sin(a*math.pi*0.8*1.0),lerp(4.4,-3.6,a),0.1),0.1,(255,240,160),0.4)
    for s in (-0.3,0,0.3): box(R,(s,-4.5,0.2),(0.04,0.4,0.04),(0.95,0.9,0.8))
    box(R,(-0.9,-4.0,0.2),(0.25,0.4,0.1),(0.25,0.4,0.85))
    return finish(R,bloom=0.12)

def scene5(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((12,14,34),(40,30,64))
    cball(R,0,0.5,1.5)
    sh=0.5+0.5*math.sin(t*5)
    box(R,(-0.7+0.2*sh,0.5,1.6),(0.9,1.5,0.08),(0.85,0.85,0.95))
    for i in range(6):
        a=sstep(1+i*0.5,1.6+i*0.5,t)
        hazy(R,(-1.2+0.05*i,0.5+0.3*math.sin(i),1.7),0.5*a,(255,255,255),0.5*a)
    for i in range(12): ball(R,(0.4+0.9*math.sin(i),0.5+1.2*math.cos(i*1.7),1.55),0.05,(0.3,0.15,0.1))
    return finish(R,bloom=0.14)

def scene6(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((12,14,34),(40,30,64))
    cball(R,0,1.4,1.3,rough=True)
    for i in range(16): ball(R,(-0.8+0.2*i%1.6,1.4+math.sin(i*2.3)*1.0,1.3),0.04,(0.2,0.1,0.08))
    f=sstep(0.5,8,t)
    for k in range(12):
        a=k/11
        hazy(R,(-1.4*math.sin(a*2.6),lerp(-0.5,-3.8,a),0.3),0.13,(255,240,160),0.6)
    cball(R,-1.4*math.sin(f*2.6),lerp(-0.5,-3.8,f),0.35)
    hazy(R,(-2.4,-2.4,0.5),1.0,(255,200,120),0.3+0.2*math.sin(t*4))
    return finish(R,bloom=0.14)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
