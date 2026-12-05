from scenes_base import *
GOLD=(1.0,0.8,0.2); BLUEA=(0.15,0.4,0.85); YEL=(1.0,0.85,0.2); SKIN=(0.88,0.7,0.58); GY=-4.4
def H(m): return GY+0.8*m
def CAM(): set_cam((0,-1.0,10.5),(0,-1.0,0))
def arena(R,col=(0.18,0.2,0.32)):
    box(R,(0,GY-0.3,-0.3),(3.4,0.3,0.1),(0.35,0.3,0.28))
    box(R,(0,GY-0.05,-0.31),(3.4,0.05,0.05),(0.9,0.3,0.25))
def standards(R,h,col=(0.75,0.75,0.8),x=1.3):
    for sx in (-1,1): box(R,(sx*x,(H(0)+H(h+0.4))/2,0),(0.05,(H(h+0.4)-H(0))/2,0.05),col)
def bar(R,h,col=GOLD,x=1.3,glow=0.0):
    box(R,(0,H(h),0.0),(x,0.035,0.035),col)
    if glow>0: hazy(R,(0,H(h),0.3),1.2,(255,210,70),glow)
def mat(R): box(R,(1.9,GY+0.15,0.1),(0.9,0.15,0.5),(0.2,0.45,0.9))
def athlete(R,x,y,ang=0.0,col=BLUEA,s=1.0,armsup=False):
    M=rotmat((0,0,1),ang)
    c=np.array([x,y,0.0])
    def P(dx,dy): 
        v=M@np.array([dx,dy,0.0]); return tuple(c+v)
    box(R,P(0,0),(0.1*s,0.28*s,0.08*s),col,M=M)
    ball(R,P(0,0.4*s),0.13*s,SKIN)
    ball(R,P(0,0.46*s),0.13*s,(0.9,0.75,0.3))
    for sx in (-1,1): box(R,P(sx*0.05*s,-0.55*s),(0.045*s,0.27*s,0.05*s),(0.95,0.95,0.2),M=M)
    for sx in (-1,1):
        if armsup: box(R,P(sx*0.1*s,0.45*s),(0.035*s,0.25*s,0.04*s),col,M=M)
        else: box(R,P(sx*0.13*s,0.0),(0.035*s,0.22*s,0.04*s),col,M=M)
def pole(R,p0,p1,bend,col=(0.9,0.55,0.15),n=22):
    p0=np.array(list(p0)+[0.0]*(3-len(p0)),float); p1=np.array(list(p1)+[0.0]*(3-len(p1)),float); d=p1-p0
    nrm=np.array([-d[1],d[0],0.0]); nl=np.linalg.norm(nrm)+1e-9; nrm=nrm/nl
    ctrl=(p0+p1)/2+nrm*bend
    prev=None
    for i in range(n+1):
        u=i/n; q=(1-u)**2*p0+2*u*(1-u)*ctrl+u*u*p1
        ball(R,tuple(q),0.045,col)
def sparks(R,x,y,t,n=10,col=(255,210,80)):
    for i in range(n):
        u=(t*0.6+i/n)%1.0; a=i*2.4
        hazy(R,(x+0.5*u*math.cos(a),y+0.5*u*math.sin(a),0.4),0.12,col,0.8*(1-u))
def base(): 
    lg(); CAM(); R=sky((14,22,48),(40,50,90),seed=3); arena(R); return R

def scene1(t):
    R=base(); standards(R,6.0); bar(R,6.0); mat(R)
    u=sstep(0.5,7.0,t)
    if t<2.5: x=-2.8+ (t/2.5)*1.6; y=GY+0.9; ang=0
    else:
        v=(t-2.5)/5.0; v=max(0,min(1,v)); x=-1.2+v*3.3
        y=GY+0.9+0.8*5.2*math.sin(math.pi*min(1,v*1.0))
        ang=sstep(0.15,0.5,v)*1.4-sstep(0.55,0.9,v)*1.4
    athlete(R,x,y,ang,s=1.0)
    # contador de records: 15 marcas
    n=int(max(0,(t-1.0)/0.5)); n=min(15,n)
    for i in range(15):
        c=GOLD if i<n else (0.25,0.27,0.35)
        box(R,(-2.7,GY+0.5+i*0.3,0),(0.12,0.05,0.04),c)
    if n>=15: sparks(R,-2.7,GY+3.0,t)
    return finish(R,bloom=0.08)

def scene2(t):
    R=base(); standards(R,6.31); bar(R,6.31,GOLD,glow=0.35); box(R,(0,H(6.30)-0.005,0.0),(1.3,0.03,0.03),(0.6,0.6,0.65))
    mat(R)
    v=max(0,min(1,t/8.0)); x=-2.6+v*3.9; y=GY+0.9+0.8*5.4*math.sin(math.pi*v)
    ang=sstep(0.2,0.5,v)*1.4-sstep(0.55,0.9,v)*1.4
    athlete(R,x,y,ang)
    # lupa: dos barras con 1 cm exagerado
    a=sstep(3,5,t)
    box(R,(1.5,-3.1,0.6),(1.15,0.8,0.02),(0.08,0.1,0.18))
    box(R,(1.5,-3.1,0.65),(1.1,0.04,0.02),(0.6,0.6,0.65)); box(R,(1.5,-2.75,0.65),(1.1,0.04,0.02),GOLD)
    for sx in (-1,1): box(R,(1.5+sx*1.2,-3.1,0.62),(0.04,0.8,0.02),(0.9,0.9,0.95))
    box(R,(1.5,-2.925,0.66),(0.015,0.175,0.01),(0.9,0.3,0.3))
    return finish(R,bloom=0.1)

def scene3(t):
    R=base(); standards(R,6.5)
    a=sstep(0.5,2,t); b=sstep(2.5,4,t); c=sstep(4.5,6,t)
    bar(R,6.16,(0.9,0.25,0.25)) if a>0 else None
    if b>0: bar(R,6.30,(0.6,0.6,0.65))
    if c>0: bar(R,6.31,GOLD,glow=0.35)
    # marcador lateral con regla
    for k in range(7): box(R,(-2.9,H(k),0),(0.15 if k%2==0 else 0.08,0.02,0.02),(0.8,0.8,0.85))
    # Lavillenie (rojo) y Duplantis (azul) al pie
    athlete(R,-2.0,GY+0.9,0,col=(0.85,0.25,0.25),s=0.9)
    athlete(R,2.0,GY+0.9,0,col=BLUEA,s=0.9,armsup=True)
    if c>0.5: sparks(R,0,H(6.31),t)
    return finish(R,bloom=0.1)

def scene4(t):
    R=base()
    run=min(1,t/4.0)
    x=-2.7+run*3.2; y=GY+0.9
    plant=sstep(4.0,5.5,t); lift=sstep(5.5,9.0,t)
    if t<4.0:
        athlete(R,x,y,0,armsup=True)
        pole(R,(x+0.1,y+0.1,0),(x+1.9,y+1.2,0),0.0)
        # estela cinetica azul
        for k in range(8): hazy(R,(x-0.3-0.25*k,y,0.2),0.35,(100,170,255),0.6*(1-k/8))
    else:
        # garrocha plantada en x_p, se dobla (energia elastica naranja)
        xp=0.9
        bend=0.9*plant*(1-0.5*lift)
        top=(xp-0.2-1.3*lift*0.4, y+0.9+3.0*(1-0.4*plant)+2.0*lift)
        pole(R,(xp,GY+0.1,0),top,-bend)
        athlete(R,top[0]-0.1,top[1],0.5*sstep(0.3,1,lift),armsup=True)
        hazy(R,((xp+top[0])/2,(GY+top[1])/2,0.4),2.0,(255,150,60),0.4*plant)
    return finish(R,bloom=0.1)

def scene5(t):
    lg(); CAM(); R=sky((14,22,48),(40,50,90),seed=3)
    # regla de alturas, columnas
    base_y=GY
    box(R,(0,GY-0.1,0),(2.6,0.06,0.05),(0.8,0.8,0.85))
    # columna de energia cinetica -> 5.1 m
    g=sstep(0.5,3.5,t)
    h1=5.1*g
    box(R,(-1.2,GY+0.8*h1/2,0),(0.5,0.8*h1/2+0.001,0.2),(0.3,0.6,1.0))
    hazy(R,(-1.2,GY+0.8*h1,0.4),0.9,(120,180,255),0.5*g)
    # linea del record 6.31
    box(R,(0.9,H(6.31),0),(1.7,0.03,0.03),GOLD)
    box(R,(-1.2,H(5.1),0),(0.9,0.02,0.03),(0.8,0.9,1.0))
    # hueco que falta
    gap=sstep(4,6,t)
    if gap>0:
        box(R,(-1.2,(H(5.1)+H(6.31))/2,0),(0.5,(H(6.31)-H(5.1))/2,0.2),(1.0,0.5,0.15)*1 if False else (0.95,0.45,0.15))
        hazy(R,(-1.2,(H(5.1)+H(6.31))/2,0.4),1.6,(255,150,60),0.4*gap)
    hazy(R,(0.9,H(6.31),0.3),1.5,(255,210,70),0.4)
    return finish(R,bloom=0.1)

def scene6(t):
    R=base(); standards(R,6.0); bar(R,6.0)
    xp=0.9
    v=sstep(0,8,t)
    top=(xp-0.4-0.3*v, H(5.3)+0.6*v)
    pole(R,(xp,GY+0.1,0),top,-0.2*(1-v))
    athlete(R,top[0]-0.1,top[1]+0.2,sstep(0.5,1,v)*1.3,armsup=True)
    # empuje muscular: chispas doradas en el atleta
    sparks(R,top[0],top[1]+0.2,t,n=14)
    hazy(R,(top[0],top[1]+0.2,0.4),1.3,(255,210,70),0.35+0.2*math.sin(t*5))
    return finish(R,bloom=0.1)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
