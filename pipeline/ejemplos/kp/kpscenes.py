from scenes_base import *
import random
BLUE=(0.25,0.5,1.0); GOLD=(1.0,0.8,0.2); SKIN=(0.88,0.7,0.58)
TEAMC=[(0.9,0.3,0.3),(0.3,0.8,0.4),(0.9,0.7,0.2),(0.7,0.4,0.9),(0.3,0.8,0.9),(0.95,0.5,0.2),(0.9,0.4,0.7),(0.6,0.9,0.3),(0.5,0.5,0.95)]
def road(R,t,speed=2.4,col=(0.3,0.31,0.35)):
    box(R,(0,0,-0.2),(1.8,7,0.1),col)
    box(R,(-2.2,0,-0.25),(0.9,7,0.05),(0.2,0.45,0.25)); box(R,(2.2,0,-0.25),(0.9,7,0.05),(0.2,0.45,0.25))
    for k in range(10):
        y=((k*1.3-t*speed)%13.0)-6.5
        box(R,(0,y,-0.14),(0.05,0.35,0.01),(0.9,0.9,0.9))
def tree(R,x,y):
    box(R,(x,y,0.0),(0.08,0.08,0.3),(0.4,0.28,0.15)); cone(R,(x,y,0.6),0.35,0.7,(0.15,0.5,0.25),M=rotmat((1,0,0),math.pi/2))
def trees(R,t,speed=2.4):
    for k in range(8):
        y=((k*1.8-t*speed)%14.4)-7.2
        tree(R,-2.5,y); tree(R,2.6,y+0.9)
def runner(R,x,y,col,t,ph=0.0,s=1.0):
    sw=math.sin(t*9+ph)*0.12*s
    box(R,(x,y,0.12),(0.17*s,0.1*s,0.1*s),col)
    ball(R,(x,y+0.02*s,0.3*s),0.1*s,SKIN)
    box(R,(x-0.07*s,y-0.18*s+sw,0.05),(0.04*s,0.1*s,0.04*s),(0.15,0.15,0.2))
    box(R,(x+0.07*s,y-0.18*s-sw,0.05),(0.04*s,0.1*s,0.04*s),(0.15,0.15,0.2))
def CAM(): set_cam((0,0,10.5),(0,0,0))
def base(t,sp=2.4):
    lg(); CAM(); R=sky((120,180,230),(190,220,240),seed=2); road(R,t,sp); trees(R,t,sp); return R
def trophy(R,x,y,dim=1.0):
    c=(1.0*dim,0.8*dim,0.2*dim)
    cyl(R,(x,y,0.15),0.1,0.2,c,M=rotmat((1,0,0),math.pi/2)); box(R,(x,y,0.05),(0.2,0.2,0.05),c)
    cone(R,(x,y,0.4),0.28,0.3,c,M=rotmat((1,0,0),-math.pi/2))
def cross(R,x,y,a=1.0):
    for ang in (0.78,-0.78): box(R,(x,y,0.6),(0.5,0.06,0.03),(0.9*a,0.15*a,0.15*a),M=rotmat((0,0,1),ang))

def scene1(t):
    R=base(t)
    fin=lerp(-7,1.2,sstep(0,8,t))  # linea de meta baja desde arriba
    y_line=3.8-0.0
    yl=y_line-max(0,t-5.5)*0.0
    # la meta aparece arriba y se acerca
    ym=lerp(5.5,0.6,sstep(1,7.5,t))
    box(R,(0,ym,0.0),(1.8,0.07,0.02),(0.95,0.95,0.95))
    for sx in (-1,1): box(R,(sx*1.75,ym,0.4),(0.07,0.07,0.45),(0.9,0.2,0.2))
    box(R,(0,ym,0.85),(1.75,0.07,0.07),(0.9,0.2,0.2))
    ry=-1.6+max(0,t-7.0)*0.8
    runner(R,0,ry,BLUE,t,s=1.8)
    trophy(R,-1.6,-3.4); cross(R,-1.6,-3.4, sstep(7,9,t))
    return finish(R,bloom=0.06)

def scene2(t):
    R=base(t,2.0)
    runner(R,0,-0.5,BLUE,t,s=1.8)
    # reloj/ marcador: arco dorado de salida
    for k,sx in enumerate((-1.2,1.2)): box(R,(sx,-3.5+0.0,0.4),(0.08,0.08,0.5),GOLD)
    trophy(R,-2.4,3.0)
    # calendario: bloque rojo y pagina
    box(R,(2.2,3.2,0.1),(0.45,0.5,0.06),(0.95,0.95,0.95)); box(R,(2.2,3.55,0.17),(0.45,0.14,0.03),(0.85,0.2,0.2))
    return finish(R,bloom=0.06)

def scene3(t):
    R=base(t,2.0)
    for g in range(9):
        c=TEAMC[g]
        # cada equipo pasa de abajo hacia arriba, escalonado
        y=((g*1.5-t*0.9)%13.5)-6.7
        x=-1.0+0.5*(g%3)
        for k in range(4):
            runner(R,x+0.22*(k%2)-0.1,y-0.3*(k//2),c,t,ph=k+g,s=1.1)
    runner(R,0.0,-1.0+0.0,BLUE,t,s=1.6)
    return finish(R,bloom=0.06)

def scene4(t):
    R=base(t,2.4)
    # auto electrico con laser verde
    cy=3.4
    box(R,(0,cy,0.15),(0.45,0.8,0.2),(0.9,0.9,0.95)); box(R,(0,cy-0.1,0.4),(0.35,0.35,0.15),(0.3,0.4,0.55))
    for sx in (-1,1): 
        for sy in (-1,1): box(R,(sx*0.45,cy+sy*0.5,0.05),(0.08,0.15,0.15),(0.1,0.1,0.1))
    hz=0.7+0.3*math.sin(t*6)
    box(R,(0,cy-1.0,-0.12),(0.04,0.5,0.01),(0.2,1.0,0.3)); hazy(R,(0,cy-1.0,0.0),0.6,(80,255,100),0.6*hz)
    hazy(R,(0,cy-1.2,0.0),0.9,(80,255,100),0.35*hz)
    ky=-1.2
    V=[(0,1.6),(-0.4,1.2),(0.4,1.2),(-0.8,0.8),(0.8,0.8)]
    for i,(dx,dy) in enumerate(V): runner(R,dx*1.0,ky+dy,(0.9,0.3,0.3),t,ph=i,s=1.4)
    for dx in (-0.9,0.9):
        for dy in (-0.1,-0.6): runner(R,dx*1.0,ky+dy,(0.9,0.3,0.3),t,ph=dx+dy,s=1.4)
    runner(R,0,ky,BLUE,t,s=1.7)
    return finish(R,bloom=0.07)

def scene5(t):
    lg(); CAM(); R=sky((120,180,230),(190,220,240),seed=2)
    box(R,(0,0,-0.2),(2.8,7,0.1),(0.3,0.31,0.35))
    rnd=random.Random(3)
    # izquierda: corredor solo con viento fuerte
    for k in range(10):
        u=(t*0.6+k*0.1)%1.0; x=-1.9+0.18*math.sin(k*2.1); y=4.5-u*7
        hazy(R,(x,y,0.4),0.5,(255,255,255),0.8*(1-u*0.3))
        hazy(R,(x+0.5,y+0.3,0.4),0.4,(255,255,255),0.6)
    runner(R,-1.5,-2.2,BLUE,t,s=1.6)
    hazy(R,(-1.5,-1.5,0.6),1.2,(255,120,100),0.35)
    # derecha: detras de un companero, estela calmada
    runner(R,1.5,-1.5,(0.9,0.3,0.3),t,ph=1,s=1.6)
    runner(R,1.5,-2.5,BLUE,t,ph=2,s=1.6)
    for k in range(8):
        u=(t*0.6+k*0.125)%1.0; y=4.5-u*7
        for sx in (-0.95,0.95):
            x=1.5+sx*(1.0+max(0,(y+1.5))*0.0)
            if y>-1.2: hazy(R,(x,y,0.4),0.45,(255,255,255),0.8*(1-u*0.3))
    hazy(R,(1.5,-2.8,0.5),1.4,(120,200,255),0.3)
    # barras de energia
    drain_l=1-0.7*sstep(1,9,t); drain_r=1-0.3*sstep(1,9,t)
    for x,d in ((-2.4,drain_l),(0.5,drain_r)):
        box(R,(x,-4.6,0.0),(0.8,0.12,0.04),(0.2,0.2,0.25))
        box(R,(x-0.8*(1-d),-4.6,0.05),(0.8*d,0.1,0.04),(0.3,0.9,0.4) if d>0.6 else (0.95,0.5,0.2))
    return finish(R,bloom=0.06)

def scene6(t):
    R=base(t,2.4)
    ym=lerp(6.0,3.2,sstep(0,8,t))
    box(R,(0,ym,0.0),(1.8,0.07,0.02),(0.95,0.95,0.95))
    for sx in (-1,1): box(R,(sx*1.75,ym,0.4),(0.07,0.07,0.45),(0.9,0.2,0.2))
    box(R,(0,ym,0.85),(1.75,0.07,0.07),(0.9,0.2,0.2))
    # tres liebres delante que se apartan
    off=sstep(3.5,6,t)
    for i,dx in enumerate((-0.5,0.0,0.5)):
        runner(R,dx+ (dx if dx!=0 else 1.0)*off*2.0,0.2+0.0*i+off*2.5,(0.9,0.3,0.3),t,ph=i,s=1.5)
    runner(R,0,-1.2+off*1.2,BLUE,t,s=1.8)
    trophy(R,1.7,-3.4) if t<20 else None
    hazy(R,(1.7,-3.4,0.5),1.2,(255,210,80),0.3+0.3*sstep(6,9,t))
    return finish(R,bloom=0.1)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
