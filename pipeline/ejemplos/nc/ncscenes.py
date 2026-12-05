from scenes_base import *
GOLD=(1.0,0.8,0.2); SKIN=(0.88,0.7,0.58); RED=(0.85,0.15,0.2)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def hall(top=(30,22,60),bot=(70,45,90),seed=5): return sky(top,bot,seed=seed)
def gym_figure(R,px,py,ang,s=1.0,col=(0.2,0.45,0.95),arms=0.0):
    # cuerpo desde el punto px,py hacia direccion ang (0 = hacia abajo)
    d=np.array([math.sin(ang),-math.cos(ang),0.0]); c=np.array([px,py,0.3])
    M=rotmat((0,0,1),ang)
    box(R,tuple(c+d*0.55*s),(0.1*s,0.4*s,0.07*s),col,M=M)
    box(R,tuple(c+d*1.15*s),(0.06*s,0.22*s,0.05*s),(0.95,0.95,0.95),M=M)
    ball(R,tuple(c+d*0.12*s*-1),0.13*s,SKIN)
def stage_bars(R):
    box(R,(0,-3.4,-0.2),(3.0,0.1,0.8),(0.35,0.3,0.45))
    for x,y in ((-1.3,2.0),(1.5,0.5)):
        box(R,(x,y,0.3),(0.04,0.04,0.8),(0.85,0.85,0.9))
        for sx in (-0.3,0.3): box(R,(x+sx*0,y/2-1.6,0.3+sx*2.2),(0.04,y/2+1.8,0.04),(0.5,0.5,0.55))
def board(R,n_on,ghost=0.0,block=0.0,glow=0.0):
    box(R,(0,0.3,-0.2),(2.4,1.2,0.12),(0.08,0.08,0.12))
    for i in range(4):
        x=-1.65+i*1.1
        if i<3:
            on=1.0 if i<n_on else 0.15
            box(R,(x,0.3,0.0),(0.4,0.8,0.05),(1.0*on+0.1,0.75*on+0.1,0.1))
            if on>0.5: hazy(R,(x,0.3,0.3),1.2,(255,190,60),0.3)
        else:
            if ghost>0: box(R,(x,0.3,0.0),(0.4,0.8,0.05),(0.7,0.7,0.8),em=(0.2,0.2,0.3)) if ghost>0.6 else hazy(R,(x,0.3,0.2),1.0,(200,200,230),0.4*ghost)
            if block>0:
                box(R,(x+0.2*(1-block),0.3,0.4),(0.12,1.2*block,0.06),RED,em=(0.4,0.0,0.0))
def scene1(t):  # marcador con tres espacios
    lg(); CAM(); R=hall(); a=sstep(0.5,3.0,t)
    board(R,3 if t>3.0 else int(a*3.0+0.99),ghost=0.0)
    for k in range(18):  # publico
        box(R,(-3.0+k*0.35,-3.6,0.0+0.1*(k%3)),(0.12,0.2+0.1*(k%2),0.08),(0.3+0.04*k%1,0.25,0.4))
    return finish(R,bloom=0.1)
def scene2(t):  # barras: giros y salida
    lg(); CAM(); R=hall(); stage_bars(R)
    if t<5.0:
        ang=sstep(0.4,5.0,t)*math.pi*4.0; gym_figure(R,-1.3,2.0,ang,s=1.5)
    elif t<7.2:
        u=(t-5.0)/2.2; x=lerp(-1.3,2.3,u); y=2.0+3.0*u-5.2*u*u+0.0
        gym_figure(R,x,y,math.pi*4.0+u*4.0,s=1.3)
    else:
        u=sstep(7.2,8.2,t); gym_figure(R,2.3,-0.6,math.pi*0.0,s=1.3)
        hazy(R,(2.3,-2.4,0.4),0.9*u,(255,230,120),0.5*(1-u))
    return finish(R,bloom=0.1)
def scene3(t):  # jueces con paletas doradas (nota maxima)
    lg(); CAM(); R=hall((20,28,60),(50,60,110),seed=4)
    for i in range(5):
        x=-2.0+i*1.0; lit=sstep(1.0+i*0.5,1.6+i*0.5,t)
        box(R,(x,-0.4,0.0),(0.14,0.5,0.06),(0.45,0.32,0.2)); box(R,(x,0.5,0.1),(0.4,0.4,0.03),(1.0*lit+0.3*(1-lit),0.8*lit+0.3*(1-lit),0.2*lit+0.35*(1-lit)))
        if lit>0.5: hazy(R,(x,0.5,0.3),1.2,(255,210,70),0.5*lit)
    h=sstep(4.5,6.5,t); ball(R,(0,3.3,0.2),0.6*h,GOLD,em=(0.5,0.4,0.0))
    return finish(R,bloom=0.12)
def scene4(t):  # marcador sin espacio para el cuarto digito
    lg(); CAM(); R=hall()
    g=sstep(0.5,2.5,t); b=sstep(4.0,6.0,t)
    board(R,3,ghost=g*(1-0.0),block=b)
    return finish(R,bloom=0.1)
def scene5(t):  # empresa de marcadores pregunta / le dicen que no
    lg(); CAM(); R=hall((30,36,70),(60,70,110),seed=8)
    a=sstep(0.5,2.0,t); c=sstep(4.0,6.0,t)
    box(R,(-1.8,-0.6,0.0),(0.35,0.9,0.1),(0.3,0.5,0.9)); ball(R,(-1.8,0.7,0.0),0.3,SKIN)
    box(R,(1.8,-0.6,0.0),(0.35,0.9,0.1),(0.5,0.5,0.55)); ball(R,(1.8,0.7,0.0),0.3,SKIN)
    # globos de dialogo vacios: bloque con cuatro barritas / luego una sola barra roja
    box(R,(-0.8,1.8,0.2),(1.0,0.5,0.04),(0.9,0.9,0.95)) if a>0.3 else None
    for i in range(4): box(R,(-1.2+0.35*i,1.8,0.3),(0.08,0.3,0.03),(0.2,0.2,0.3))
    if c>0.1: box(R,(0.9,1.8,0.2),(1.0*c,0.5,0.04),(0.85,0.2,0.2),em=(0.3,0,0))
    return finish(R,bloom=0.08)
def scene6(t):  # ella cree 9.9: figura con brazos arriba, marcador detras
    lg(); CAM(); R=hall()
    board(R,3)
    box(R,(0,-2.2,0.4),(0.15,0.5,0.08),(0.2,0.45,0.95)); ball(R,(0,-1.4,0.4),0.2,SKIN)
    a=sstep(1.0,3.0,t)
    for sx in (-1,1): box(R,(sx*0.4*(0.3+0.7*a),-1.6+0.5*a,0.4),(0.05,0.4,0.04),(0.95,0.95,0.95),M=rotmat((0,0,1),sx*(1.0-0.8*a)))
    # siete dieces: barritas doradas y tres medallas
    for j in range(7):
        k=sstep(4.0+j*0.35,4.5+j*0.35,t); box(R,(-2.2+j*0.45,2.7,0.5),(0.12,0.4*k,0.05),GOLD)
    for j in range(3):
        k=sstep(7.0+j*0.5,7.6+j*0.5,t); ball(R,(-1.2+j*1.2,3.5-0.0,0.5),0.38*k,GOLD,em=(0.5,0.4,0.0))
    return finish(R,bloom=0.1)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
