from scenes_base import *
SKIN=(0.35,0.22,0.15); GREEN=(0.1,0.6,0.25); YEL=(0.95,0.8,0.15); RED=(0.85,0.15,0.15); GOLD=(1.0,0.8,0.2)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def road(R,y=-3.0): box(R,(0,y-0.3,-0.3),(3.4,0.3,0.6),(0.3,0.3,0.34))
def runner(R,x,y,ph,col=GREEN,shoes=False,s=1.0):
    box(R,(x,y+0.9*s,0.2),(0.15*s,0.4*s,0.1*s),col); ball(R,(x,y+1.5*s,0.2),0.17*s,SKIN)
    for k,sg in enumerate((1,-1)):
        a=0.9*math.sin(ph+k*math.pi); M=rotmat((0,0,1),a)
        c=np.array([x,y+0.55*s,0.2]); d=M@np.array([0,-0.4*s,0])
        box(R,tuple(c+d),(0.06*s,0.4*s,0.06*s),SKIN,M=M)
        f=M@np.array([0.08*s,-0.82*s,0]); box(R,tuple(c+f),(0.13*s,0.05*s,0.06*s),(0.55,0.35,0.2) if shoes else SKIN,M=M)
        b=-0.8*math.sin(ph+k*math.pi); Mb=rotmat((0,0,1),b); ca=np.array([x,y+1.2*s,0.2]); da=Mb@np.array([0,-0.3*s,0])
        box(R,tuple(ca+da),(0.05*s,0.28*s,0.05*s),SKIN,M=Mb)
def scene1(t):
    lg(); CAM(); R=sky((235,150,80),(250,200,130),seed=1); road(R)
    x=lerp(-2.6,2.2,sstep(0.5,9.0,t)); runner(R,x,-2.5,t*9.0,s=1.3)
    box(R,(0,-3.6,0.1),(3.4,0.05,0.05),(0.9,0.9,0.9)); ball(R,(2.4,1.8,-0.5),0.8,(1.0,0.85,0.4),em=(0.6,0.4,0.0))
    return finish(R,bloom=0.1)
def scene2(t):  # zapatos que no le quedan, descalzo
    lg(); CAM(); R=sky((60,70,110),(120,120,150),seed=2); road(R,-2.2)
    for k in range(2):
        a=sstep(0.5,3.0,t); sx=-1.8-1.2*sstep(3.5,6.0,t); 
        box(R,(sx+k*0.9,-1.7+0.15*math.sin(t*5*a+k),0.3),(0.4,0.15,0.2),(0.3,0.5,0.9))
    u=sstep(2.0,4.0,t)
    box(R,(1.4,-1.4,0.3),(0.3*u+0.01,0.45*u+0.01,0.2),SKIN); box(R,(1.4+0.3*u,-1.8,0.3),(0.4*u+0.01,0.1,0.2),SKIN)
    for j in range(5): ball(R,(1.7+0.0*j+0.1*u,-1.62+0.12*j*u,0.4),0.06*u+0.001,SKIN)
    # ampollas: puntos rojos
    for i in range(3):
        b=sstep(1.0+i*0.4,1.6+i*0.4,t)*(1-sstep(3.5,4.5,t)); ball(R,(-1.8+i*0.6,-1.2,0.5),0.11*b+0.001,RED)
    return finish(R,bloom=0.08)
def torch(R,x,y,t,n):
    box(R,(x,y-0.5,0.2),(0.05,0.5,0.05),(0.4,0.25,0.12)); hazy(R,(x,y+0.15,0.3),0.7+0.15*math.sin(t*8+n),(255,160,50),0.8)
def scene3(t):  # tarde que cae y antorchas
    lg(); CAM(); k=sstep(0,10,t); R=sky((int(240-190*k),int(140-100*k),int(70-10*k)),(int(250-170*k),int(190-140*k),int(120-30*k)),seed=3); road(R)
    ball(R,(-1.5,2.0-3.2*sstep(0,8,t),-0.5),0.9,(1.0,0.8,0.4),em=(0.6,0.4,0.0))
    for i in range(9):
        if t>2.5+i*0.5: torch(R,-3.0+i*0.75,-1.9,t,i)
    return finish(R,bloom=0.1)
def arch(R,x,y,s=1.0,glow=0.0):
    c=(0.85,0.8,0.7)
    for dx in (-1.0,0.0,1.0): box(R,(x+dx*0.9*s,y,0.0),(0.25*s,1.1*s,0.3*s),c)
    box(R,(x,y+1.2*s,0.0),(1.45*s,0.25*s,0.3*s),c); box(R,(x,y+1.7*s,0.0),(1.1*s,0.25*s,0.3*s),c)
    if glow>0: hazy(R,(x,y+0.4*s,0.4),4.0*s,(255,220,120),0.4*glow)
def scene4(t):  # llegada al Arco, reloj de tiempo
    lg(); CAM(); R=sky((30,30,70),(70,60,100),seed=4); road(R)
    arch(R,1.3,-1.2,1.3,glow=sstep(5,7,t))
    x=lerp(-3.0,0.9,sstep(0.5,6.0,t)); runner(R,x,-2.5,t*9.0*(1-0.8*sstep(6,7,t)),s=1.3)
    for i in range(6):
        if t>1.0+i*0.5: torch(R,-3.0+i*0.5,-1.9,t,i)
    # barra de tiempo: 2:15:16 como barra que se llena
    box(R,(0,3.0,0.1),(2.6*sstep(0.5,8,t)+0.01,0.1,0.05),GOLD); 
    return finish(R,bloom=0.1)
def scene5(t):  # ventaja de 25 s y oro
    lg(); CAM(); R=sky((30,30,70),(70,60,100),seed=5); road(R)
    xa=lerp(-2.2,2.0,sstep(0.5,5.0,t)); xb=lerp(-2.8,0.6,sstep(0.5,5.0,t))
    runner(R,xa,-2.5,t*9.0,s=1.2); runner(R,xb,-2.5,t*9.0+1.0,col=(0.7,0.7,0.8),shoes=True,s=1.2)
    box(R,(0.5*(xa+xb),-1.0,0.2),(0.5*abs(xa-xb)+0.01,0.03,0.03),RED)
    m=sstep(5.5,7.5,t); ball(R,(0,2.6,0.3),0.6*m+0.001,GOLD,em=(0.5,0.4,0.0))
    return finish(R,bloom=0.1)
def scene6(t):  # Tokio con zapatos, mejor tiempo, y 40 dias
    lg(); CAM(); R=sky((60,70,110),(120,120,150),seed=6); road(R,-2.4)
    runner(R,-1.8,-2.2+0.0,t*9.0,shoes=True,s=1.1)
    box(R,(1.2,1.4,0.1),(1.6*sstep(0.5,2.5,t)+0.01,0.1,0.05),(0.6,0.6,0.7)); box(R,(0.9,1.1,0.1),(1.3*sstep(2.5,4.5,t)+0.01,0.1,0.05),GOLD)
    for i in range(40):
        a=sstep(5.0+i*0.05,5.3+i*0.05,t); box(R,(-2.8+(i%20)*0.29,0.0-(i//20)*0.3,0.2),(0.1*a+0.001,0.1*a+0.001,0.03),(0.85,0.9,1.0))
    h=sstep(8,9,t); box(R,(2.2,0.3,0.3),(0.25*h+0.001,0.07*h+0.001,0.03),RED); box(R,(2.2,0.3,0.3),(0.07*h+0.001,0.25*h+0.001,0.03),RED)
    return finish(R,bloom=0.08)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
