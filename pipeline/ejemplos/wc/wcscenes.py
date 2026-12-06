from scenes_base import *
FLOOR=(0.75,0.55,0.35); ORANGE=(0.95,0.45,0.1); SKIN=(0.88,0.7,0.58); GOLD=(1.0,0.8,0.2); RED=(0.85,0.15,0.15); PUR=(0.45,0.25,0.7); BLUE=(0.2,0.4,0.9)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def floor(R,y=-3.2): box(R,(0,y-0.3,-0.3),(3.4,0.3,0.6),FLOOR)
def hoop(R,x=2.0,y=1.2):
    box(R,(x+0.4,y,0.0),(0.05,0.9,0.05),(0.85,0.85,0.9)); box(R,(x+0.4,y+0.6,0.0),(0.05,0.55,0.4),(0.95,0.95,0.97))
    box(R,(x,y-0.1,0.0),(0.38,0.03,0.05),ORANGE)
    box(R,(x+0.65,-1.0,0.0),(0.05,2.2,0.05),(0.5,0.5,0.55))
def person(R,x,y,s,col,arms=0.0):
    box(R,(x,y+0.8*s,0.2),(0.14*s,0.38*s,0.1*s),col); ball(R,(x,y+1.4*s,0.2),0.16*s,SKIN)
    for sx in (-0.07,0.07): box(R,(x+sx*s,y+0.2*s,0.2),(0.05*s,0.35*s,0.05*s),(0.95,0.95,0.95))
    for sx in (-1,1): box(R,(x+sx*0.2*s,y+1.0*s+0.3*s*arms,0.2),(0.04*s,0.3*s,0.04*s),SKIN,M=rotmat((0,0,1),sx*(0.2+1.2*arms)))
def seats(R,n,filled,y=-1.0):
    for i in range(n):
        x=-3.0+(i%12)*0.5; yy=y+(i//12)*0.35
        a=1 if i<filled else 0.15
        box(R,(x,yy,-0.1),(0.12,0.1,0.05),(0.5*a+0.1,0.3*a+0.1,0.7*a+0.1))
def scene1(t):  # sin television: camara con tachado
    lg(); CAM(); R=sky((25,25,60),(60,50,100),seed=1)
    box(R,(0,0.5,0.0),(1.1,0.7,0.3),(0.3,0.3,0.35)); ball(R,(0,0.5,0.4),0.45,(0.1,0.1,0.15)); ball(R,(0,0.5,0.55),0.2,(0.4,0.6,0.9))
    c=sstep(1.5,3.0,t)
    for sg in (1,-1): box(R,(0,0.5,0.8),(1.6*c+0.001,0.08,0.05),RED,em=(0.4,0,0),M=rotmat((0,0,1),sg*0.7))
    for k in range(3): hoop(R,-0.5,-2.2) if False else None
    return finish(R,bloom=0.1)
def scene2(t):  # 4124 espectadores en cancha de hockey: hielo azul y gradas
    lg(); CAM(); R=sky((25,25,60),(60,50,100),seed=2)
    box(R,(0,-2.6,0.0),(3.0,0.1,0.8),(0.6,0.8,0.95)); box(R,(0,-2.4,0.0),(3.0,0.04,0.8),(1,1,1))
    for sx in (-1,1): box(R,(sx*3.05,-2.2,0.0),(0.05,0.5,0.8),(0.3,0.3,0.4))
    seats(R,84,int(84*sstep(1,7,t)),y=-0.8)
    return finish(R,bloom=0.08)
def scene3(t):  # 36/63 y 28/32, ademas 51% historico
    lg(); CAM(); R=sky((25,25,60),(60,50,100),seed=3)
    def bar(y,n,tot,col,s):
        a=sstep(s,s+2.0,t)
        box(R,(-2.9+tot*0.045,y,0.0),(tot*0.045,0.16,0.05),(0.3,0.3,0.4))
        box(R,(-2.9+n*0.045*a,y,0.1),(n*0.045*a+0.001,0.16,0.05),col,em=(0.2,0.15,0.0))
    bar(2.4,36,63,GOLD,0.5); bar(0.8,28,32,GOLD,3.0)
    # promedio de carrera 51% -> barra pequena roja
    a=sstep(6,8,t); box(R,(-2.9+32*0.045*0.511*a,-0.8,0.0),(32*0.045*0.511*a+0.001,0.16,0.05),RED)
    box(R,(-2.9+32*0.045,-0.8,0.0),(0.01,0.3,0.05),(0.6,0.6,0.7))
    return finish(R,bloom=0.1)
def scene4(t):  # faltas: jugadores y ruta del balon
    lg(); CAM(); R=sky((25,25,60),(60,50,100),seed=4); floor(R)
    person(R,-1.0,-3.2,2.0,PUR)
    person(R,0.8,-3.2,1.4,BLUE,arms=0.3+0.2*math.sin(t*3)); person(R,1.6,-3.2,1.4,BLUE)
    ball(R,(-1.0+0.5,-1.4+0.4*abs(math.sin(t*2)),0.4),0.2,ORANGE)
    f=sstep(2,4,t)
    for i in range(3):
        if t>2.5+i*0.8: box(R,(0.8+0.5*i,1.6,0.3),(0.3,0.04,0.02),RED,M=rotmat((0,0,1),0.7*(1 if i%2 else -1)))
    return finish(R,bloom=0.08)
def scene5(t):  # tiro 100, reloj 46 s, publico invade la cancha
    lg(); CAM(); R=sky((25,25,60),(60,50,100),seed=5); floor(R); hoop(R)
    u=sstep(1,3.5,t); x=lerp(-1.5,1.6,u); y=lerp(-1.8,1.1,u)+1.2*math.sin(u*3.14)
    ball(R,(x,y,0.4),0.2,ORANGE)
    person(R,-2.0,-3.2,2.0,PUR,arms=sstep(0.5,2,t))
    # reloj: barra de 46 s
    box(R,(-1.0+0.5,3.2,0.0),(1.5*(1-sstep(0,6,t))+0.01,0.1,0.05),RED)
    # publico entra
    for i in range(10):
        a=sstep(4.5+i*0.15,5.5+i*0.15,t); person(R,-3.0+i*0.65,-3.2-0.6*(1-a)+0.0,0.9*a+0.001,(0.6,0.7,0.4+0.05*i))
    return finish(R,bloom=0.08)
def scene6(t):  # foto con papel en blanco y flash
    lg(); CAM(); R=sky((25,25,60),(60,50,100),seed=6); floor(R)
    person(R,0.0,-3.2,2.2,PUR,arms=sstep(0.5,2,t))
    p=sstep(1,2.5,t); box(R,(0.0,0.5,0.4),(0.55*p+0.001,0.4*p+0.001,0.02),(0.95,0.95,0.9))
    f=sstep(3,3.3,t)*(1-sstep(3.3,4.0,t)); hazy(R,(-2.5,-0.5,0.6),3.0*f+0.001,(255,255,255),0.8*f)
    box(R,(-2.5,-0.8,0.2),(0.5,0.3,0.2),(0.25,0.25,0.3)); ball(R,(-2.2,-0.8,0.4),0.15,(0.4,0.6,0.9))
    for k in range(5):
        a=sstep(5+k*0.4,5.6+k*0.4,t); box(R,(1.2+0.2*k,-2.4,0.2),(0.1*a+0.001,0.1*a+0.001,0.03),GOLD)
    return finish(R,bloom=0.1)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
