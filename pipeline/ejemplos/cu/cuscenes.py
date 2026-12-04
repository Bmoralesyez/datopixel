from scenes_base import *
ICE=(0.75,0.88,0.97); GRAN=(0.45,0.47,0.52); RED=(0.9,0.2,0.2); GOLD=(1.0,0.8,0.2)
TOPCAM=lambda: set_cam((0,0,10.5),(0,0,0))
def rot_z(a): return rotmat((0,0,1),a)
FLAT=rotmat((1,0,0),math.pi/2)
def sheet(R):
    box(R,(0,0,-0.2),(2.4,6.5,0.1),ICE)
    for s in (-1,1): box(R,(s*2.5,0,-0.1),(0.1,6.5,0.2),(0.35,0.35,0.4))
    box(R,(0,-2.3,-0.09),(2.4,0.03,0.01),(0.9,0.2,0.2)); box(R,(0,1.0,-0.09),(2.4,0.03,0.01),(0.9,0.2,0.2))
    for r,c,z in ((1.35,(0.25,0.45,0.9),-0.08),(0.9,(0.95,0.95,0.97),-0.07),(0.5,(0.9,0.2,0.2),-0.06),(0.18,(0.95,0.95,0.97),-0.05)):
        cyl(R,(0,3.7,z),r,0.005,c,M=FLAT)
def stone(R,x,y,spin=0.0,col=GRAN,s=1.0,hcol=RED):
    cyl(R,(x,y,0.05),0.38*s,0.1*s,col,M=FLAT)
    cyl(R,(x,y,0.19),0.28*s,0.05*s,(0.55,0.57,0.62),M=FLAT)
    box(R,(x,y,0.28),(0.22*s,0.045*s,0.05*s),hcol,M=rot_z(spin))
    ball(R,(x+0.22*s*math.cos(spin),y+0.22*s*math.sin(spin),0.3),0.07*s,hcol)
def easeout(u): u=max(0,min(1,u)); return 1-(1-u)**2
def curve_x(y,y0,y1,dx,x0=-0.5):
    u=(y-y0)/(y1-y0); return x0+dx*u*u
def trail(R,pts,col=GOLD,sz=0.16,al=0.8):
    for (x,y) in pts: hazy(R,(x,y,0.0),sz,(int(col[0]*255),int(col[1]*255),int(col[2]*255)),al)

def scene1(t):
    lg(); TOPCAM(); R=sky((18,30,60),(40,60,100),seed=5); sheet(R)
    u=easeout(t/8.5); y=lerp(-5.0,3.0,u); x=curve_x(y,-5.0,3.0,1.5)
    pts=[(curve_x(yy,-5.0,3.0,1.5),yy) for yy in [lerp(-5.0,y,k/24) for k in range(25)]]
    trail(R,pts); stone(R,x,y,spin=-t*1.6)
    return finish(R,bloom=0.1)

def scene2(t):
    lg(); TOPCAM(); R=sky((18,30,60),(40,60,100),seed=5); sheet(R)
    u=easeout(t/8.0); y=lerp(-5.0,2.4,u)
    # idea antigua: curva al lado contrario (fantasma rojo que se desvanece)
    xg=curve_x(y,-5.0,2.4,-1.4,0.5)
    fade=1-sstep(4.5,8,t)*0.8
    stone(R,xg,y,spin=-t*1.6,col=(0.6,0.3,0.3),hcol=(0.7,0.2,0.2))
    trail(R,[(curve_x(yy,-5.0,2.4,-1.4,0.5),yy) for yy in [lerp(-5.0,y,k/24) for k in range(25)]],(0.9,0.25,0.25),0.14,0.55*fade)
    # curva real hacia la derecha
    xr=curve_x(y,-5.0,2.4,1.4,0.5)
    trail(R,[(curve_x(yy,-5.0,2.4,1.4,0.5),yy) for yy in [lerp(-5.0,y,k/24) for k in range(25)]])
    stone(R,xr,y,spin=-t*1.6)
    return finish(R,bloom=0.1)

def scene3(t):
    lg(); TOPCAM(); R=sky((18,30,60),(40,60,100),seed=5); sheet(R)
    u=easeout(t/8.5); y=lerp(-5.0,2.6,u); x=curve_x(y,-5.0,2.6,1.1,0.0)
    ang=-t*1.6
    # rayas que deja el borde delantero y que guian al trasero
    for k in range(22):
        yy=lerp(-5.0,y,k/22.0)-0.0
        xx=curve_x(yy,-5.0,2.6,1.1,0.0)
        if yy<y-0.3: box(R,(xx+0.12,yy+0.38,-0.07),(0.015,0.08,0.005),(0.2,0.35,0.55))
    stone(R,x,y,spin=ang)
    ball(R,(x+0.1,y-0.36,0.25),0.09,GOLD,em=(0.9,0.6,0.0))
    hazy(R,(x+0.1,y+0.38,0.1),0.35,(255,200,80),0.6)
    return finish(R,bloom=0.12)

def scene4(t):
    lg(); TOPCAM(); R=sky((18,30,60),(40,60,100),seed=5); sheet(R)
    cols=[((0.3,0.6,1.0),-1.4),((0.4,0.9,0.5),-0.2),((0.8,0.5,1.0),1.0)]
    u=easeout(t/8.5); y=lerp(-5.0,2.0,u)
    for i,(c,x0) in enumerate(cols):
        dx=0.5+0.5*i
        x=curve_x(y,-5.0,2.0,dx,x0)
        trail(R,[(curve_x(yy,-5.0,2.0,dx,x0),yy) for yy in [lerp(-5.0,y,k/20) for k in range(21)]],c,0.14,0.7)
        stone(R,x,y,spin=-t*1.4,hcol=c,s=0.8)
    return finish(R,bloom=0.1)

def scene5(t):
    lg(); set_cam((0,0.4,7.5),(0,0.4,0)); R=sky((18,30,60),(40,60,100),seed=5)
    box(R,(0,-1.6,0),(3.2,0.5,1.0),ICE)
    import random; rnd=random.Random(4)
    xs=[-2.7+0.34*k+rnd.uniform(-0.05,0.05) for k in range(17)]
    for x in xs: ball(R,(x,-1.05,0.0),0.12,(0.97,0.98,1.0))
    # piedra: anillo exterior en contacto, centro rebajado
    lift=lerp(0.9,0.0,sstep(0.5,3.0,t))
    y0=-0.62+lift
    for s in (-1,1): box(R,(s*1.8,y0+0.05,0),(0.7,0.1,0.5),GRAN)
    box(R,(0,y0+0.25,0),(1.3,0.25,0.5),GRAN)
    box(R,(0,y0+0.7,0),(0.5,0.12,0.4),RED)
    if t>3.0:
        a=0.6+0.4*math.sin(t*3)
        for x in xs:
            if abs(x)>1.05 and abs(x)<2.5: hazy(R,(x,-0.93,0.3),0.35,(255,210,80),a)
    return finish(R,bloom=0.12)

def sweeper(R,x,y,col,ph):
    box(R,(x,y,0.3),(0.22,0.14,0.28),col)
    ball(R,(x,y,0.65),0.17,(0.85,0.65,0.5))
    bx=x+0.3*math.sin(ph); box(R,(bx,y+0.45,0.12),(0.3,0.06,0.04),(0.25,0.25,0.3))
    box(R,(x+0.1*math.sin(ph),y+0.25,0.2),(0.03,0.28,0.03),(0.3,0.3,0.35),M=None)

def scene6(t):
    lg(); TOPCAM(); R=sky((18,30,60),(40,60,100),seed=5); sheet(R)
    u=easeout(t/8.8); y=lerp(-5.0,3.3,u); ysw=y+0.9+0.0
    # fantasma gris: la piedra sin barrido se detendria antes
    ug=easeout(t/8.8); yg=lerp(-5.0,0.4,ug)
    stone(R,0.0,yg,spin=0,col=(0.3,0.32,0.36),hcol=(0.4,0.4,0.45),s=0.9)
    # calor delante de la piedra
    for k in range(6):
        hazy(R,(0.0+0.1*math.sin(t*5+k),y+0.8+k*0.22,0.0),0.9,(255,170,70),0.35*(1-k/7.0))
    stone(R,0.0,y,spin=-t*1.2)
    sweeper(R,-0.45,min(y+1.1,4.8),(0.2,0.45,0.9),t*9)
    sweeper(R,0.45,min(y+1.1,4.8),(0.9,0.3,0.3),t*9+1.5)
    return finish(R,bloom=0.1)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
