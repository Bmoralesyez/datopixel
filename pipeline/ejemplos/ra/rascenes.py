from scenes_base import *
import random
GOLD=(1.0,0.8,0.2); SKIN=(0.88,0.7,0.58); GY=-2.8
def CAM(): set_cam((0,0,10.5),(0,0,0))
def base(col_top=(18,26,52),col_bot=(46,56,96)):
    lg(); CAM(); R=sky(col_top,col_bot,seed=7)
    box(R,(0,GY-0.5,-0.2),(3.4,0.5,0.1),(0.7,0.28,0.22))
    box(R,(0,GY,-0.19),(3.4,0.02,0.02),(0.95,0.95,0.95))
    return R
def sprinter(R,x,y,col,pose=0.0,t=0.0,s=1.0,ph=0.0):
    # pose 0 = agachado en bloques ("set"), 1 = corriendo
    lean=lerp(-1.0,-0.35,pose)
    M=rotmat((0,0,1),lean)
    def P(dx,dy):
        v=M@np.array([dx,dy,0.0]); return (x+v[0]*s,y+v[1]*s,0.0)
    box(R,P(0,0.0),(0.11*s,0.3*s,0.08*s),col,M=M)
    ball(R,P(0.02,0.42),0.13*s,SKIN)
    sw=math.sin(t*12+ph)*0.35*pose
    for k,sg in enumerate((-1,1)):
        ang=lean+ (sw*sg if pose>0 else 0.0)
        Ml=rotmat((0,0,1),(0.5 if k else 0.1)*(1-pose)+ang*pose*1.2 + (0 if pose>0 else lean*0.0))
        box(R,(x+0.04*s*sg,y-0.5*s,0.0),(0.045*s,0.25*s,0.05*s),(0.15,0.15,0.2),M=Ml)
    ma=rotmat((0,0,1),lerp(0.2,-0.9,pose))
    box(R,(x+0.15*s,y-0.1*s,0.1),(0.04*s,0.25*s,0.04*s),col,M=ma)
def blocks(R,x): 
    box(R,(x,GY+0.05,0.0),(0.12,0.06,0.15),(0.4,0.4,0.45)); box(R,(x+0.45,GY+0.05,0.0),(0.12,0.06,0.15),(0.4,0.4,0.45))
def card(R,x,y,col=(0.9,0.15,0.15)): box(R,(x,y,0.3),(0.28,0.4,0.03),col)
def scale(R,y,x0=-2.5,x1=2.5): 
    box(R,((x0+x1)/2,y,0),((x1-x0)/2,0.04,0.03),(0.8,0.85,0.95))
    for k in range(5): box(R,(x0+(x1-x0)*k/4,y,0),(0.025,0.12 if k in (0,4) else 0.07,0.03),(0.8,0.85,0.95))
def gun(R,x,y,t,fire):
    box(R,(x,y,0.1),(0.28,0.08,0.08),(0.2,0.2,0.22)); box(R,(x-0.2,y-0.15,0.1),(0.07,0.15,0.08),(0.3,0.2,0.1))
    if fire>0: hazy(R,(x+0.4,y,0.3),1.2,(255,220,120),0.8*fire)

def scene1(t):
    R=base(); scale(R,2.4)
    box(R,(0,2.4,0.05),(0.025,0.5,0.04),(1.0,1.0,1.0)); hazy(R,(0,2.4,0.3),0.9,(255,240,180),0.5)
    u=sstep(0.5,4.5,t); mx=lerp(-2.5,-0.07,u)
    box(R,(mx,2.4,0.1),(0.05,0.4,0.05),(0.95,0.25,0.25)); ball(R,(mx,2.95,0.1),0.1,(0.95,0.25,0.25))
    blocks(R,-1.5); sprinter(R,-1.35,GY+0.6,(0.95,0.5,0.15),pose=0.0)
    gun(R,-2.7,GY+0.5,t,max(0,1-abs(t-0.5)*3))
    if t>5.5: card(R,1.2,GY+1.2+0.3*math.sin(t*3)*0)
    return finish(R,bloom=0.08)

def scene2(t):
    R=base(); gun(R,-2.7,GY+0.5,t,max(0,1-abs(t-1.0)*3))
    blocks(R,-1.3)
    early=t>1.0
    sprinter(R,-1.15+max(0,t-1.0)*0.5,GY+0.6,(0.95,0.5,0.15),pose=sstep(1.0,1.6,t),t=t)
    # ondas de sonido
    if t>1.0:
        for k in range(4):
            r=((t-1.0)*2.0+k*0.5)%2.0*1.2
            hazy(R,(-2.4+r,GY+0.5,0.2),0.35,(255,255,255),0.6*(1-r/2.4)) if r<2.4 else None
    # barra de tiempo: 0.1 s
    scale(R,2.4)
    box(R,(0,2.4,0.05),(0.025,0.5,0.04),(1,1,1))
    box(R,(-1.25,2.4,0.1),(1.25*sstep(1,2.5,t)+0.001,0.1,0.05),(0.95,0.7,0.2))
    return finish(R,bloom=0.08)

def scene3(t):
    R=base()
    fin=[(0.15,0.3,0.8)]
    rnd=random.Random(5)
    for i in range(5):
        x=-1.8+i*0.9
        sprinter(R,x,GY+0.6,(0.9,0.9,0.95),pose=1.0,t=t,ph=i,s=0.8)
        # tarjeta bandera de Finlandia
        box(R,(x,GY+1.7,0.2),(0.25,0.17,0.02),(0.97,0.97,1.0)); box(R,(x-0.07,GY+1.7,0.22),(0.04,0.17,0.01),(0.1,0.3,0.8)); box(R,(x,GY+1.7,0.22),(0.25,0.03,0.01),(0.1,0.3,0.8))
    # dispersion con pocos puntos
    scale(R,2.0)
    pts=[(-0.9,2.6),(-0.4,2.9),(-0.1,2.5),(0.3,3.0),(0.6,2.7),(-0.6,3.2),(0.9,3.1),(0.1,3.4)]
    n=int(min(len(pts),max(0,(t-0.8)/0.7)))
    for i in range(n): ball(R,(pts[i][0],pts[i][1],0.1),0.1,GOLD,em=(0.4,0.3,0.0))
    box(R,(0,3.0,0.05),(0.02,0.8,0.03),(1,1,1))
    return finish(R,bloom=0.08)

def scene4(t):
    R=base()
    gun(R,-2.7,GY+0.5,t,max(0,1-abs(t-1.0)*3))
    for i,(c) in enumerate([(0.2,0.7,0.3),(0.9,0.3,0.3),(0.3,0.5,0.9)]):
        blocks(R,-1.7+i*0.0)
    # Bolt: verde y amarillo, sale antes
    go=sstep(0.6,1.2,t)
    sprinter(R,-1.5+go*0.3,GY+0.6,(0.9,0.85,0.15),pose=go,t=t)
    # los demas quietos hasta 2 s
    for i,c in enumerate([(0.9,0.3,0.3),(0.3,0.5,0.9)]):
        sprinter(R,-1.5+0.0,GY+0.6+0.0,c,pose=0.0) if False else None
    if t>2.0: card(R,0.8,GY+1.4+0.1*math.sin(t*4)); card(R,1.3,GY+1.4,(0.95,0.85,0.2))
    # ganador dorado
    if t>5: 
        a=sstep(5,6.5,t)
        sprinter(R,lerp(-2.5,1.6,a),GY+0.6+1.4,(0.95,0.85,0.2),pose=1.0,t=t,s=0.9)
        ball(R,(lerp(-2.5,1.6,a),GY+2.4,0.3),0.12,GOLD)
    return finish(R,bloom=0.08)

def scene5(t):
    R=base()
    # bloque con sensor
    box(R,(-1.2,GY+0.1,0.0),(0.4,0.1,0.25),(0.4,0.4,0.45))
    pulse=0.5+0.5*math.sin(t*6)
    hazy(R,(-1.2,GY+0.25,0.3),0.7,(120,255,160),0.5+0.3*pulse)
    sprinter(R,-1.1,GY+0.75,(0.95,0.5,0.15),pose=0.0)
    # luz de reaccion
    ball(R,(-2.7,GY+1.7,0.2),0.18,(1.0,0.3,0.2),em=(0.5,0.1,0.0))
    # linea de tiempo: real (verde) vs detectado (naranja, retrasado 26 ms)
    scale(R,2.6)
    a=sstep(0.8,3,t); b=sstep(3.5,6,t)
    box(R,(-2.5+1.2*a,2.9,0.1),(1.2*a+0.001,0.08,0.04),(0.3,0.9,0.5))
    box(R,(-2.5+1.2+0.35*b+(1.2*b)/2*0,2.35,0.1),(0.001+1.2*a*0+ (1.2+0.35*b)/2*0.0+0.001,0.001,0.04),(0,0,0))
    box(R,(-2.5+(1.2+0.35*b)/2,2.2,0.1),((1.2+0.35*b)/2,0.08,0.04),(0.95,0.55,0.2))
    return finish(R,bloom=0.1)

def scene6(t):
    lg(); CAM(); R=sky((18,26,52),(46,56,96),seed=7)
    box(R,(0,-3.0,-0.1),(3.0,0.04,0.03),(0.8,0.85,0.95))
    # curva de campana con barras
    n=21
    for i in range(n):
        x=-2.6+i*0.26; z=(i-n*0.45)/3.0
        h=0.1+3.2*math.exp(-z*z)*sstep(0.3+i*0.05,1.5+i*0.05,t)
        col=(0.35,0.55,0.95)
        if x>1.5: col=(0.95,0.35,0.35)
        box(R,(x,-3.0+h/2,0.0),(0.1,h/2,0.05),col)
    # umbral 0,10 s y propuesto 0,08
    a=sstep(4,5.5,t); b=sstep(6.5,8,t)
    box(R,(1.5,-0.9,0.05),(0.025,2.2,0.04),(1,1,1)) if a>0 else None
    hazy(R,(1.5,-0.9,0.3),1.0,(255,255,255),0.3*a)
    if b>0: box(R,(1.95,-0.9,0.05),(0.025,2.2,0.04),GOLD); hazy(R,(1.95,-0.9,0.3),1.0,(255,210,70),0.4*b)
    return finish(R,bloom=0.08)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
