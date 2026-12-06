from scenes_base import *
GOLD=(1.0,0.8,0.2); RED=(0.85,0.15,0.15); STEEL=(0.75,0.78,0.85)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def earth(R,a=1.0): ball(R,(0,-9.0,-3.0),8.0,(0.15,0.35,0.7)); 
def hubble(R,x,y,s=1.0,rot=0.0):
    M=rotmat((0,0,1),rot)
    box(R,(x,y,0.0),(0.45*s,1.0*s,0.45*s),STEEL,M=M); box(R,(x,y+1.05*s,0.0),(0.5*s,0.08*s,0.5*s),(0.2,0.2,0.25),M=M)
    for sx in (-1,1): box(R,(x+sx*1.6*s,y,0.0),(0.9*s,0.4*s,0.02*s),(0.15,0.2,0.5),M=M)
def blob(R,x,y,size,a): hazy(R,(x,y,0.3),size,(255,255,255),a)
def scene1(t):  # Hubble y estrellas borrosas
    lg(); CAM(); R=sky((8,8,28),(25,25,70),seed=3); earth(R)
    hubble(R,-1.8,0.5,1.1,0.4)
    for i,(x,y) in enumerate(((1.0,3.0),(2.3,1.8),(1.2,0.0),(2.4,-1.2),(0.2,1.5))): blob(R,x,y,1.4+0.3*math.sin(t*2+i),0.45)
    return finish(R,bloom=0.1)
def scene2(t):  # linea de tiempo: lanzamiento y anuncio dos meses despues
    lg(); CAM(); R=sky((8,8,28),(25,25,70),seed=4)
    box(R,(0,0,0),(3.0*sstep(0.3,3,t)+0.01,0.05,0.05),(0.7,0.7,0.85))
    a=sstep(1.0,2.0,t); ball(R,(-2.4,0,0.2),0.3*a+0.001,GOLD,em=(0.4,0.3,0.0)); box(R,(-2.4,0.9*a+0.01,0.2),(0.05,0.9*a+0.01,0.05),STEEL)
    b=sstep(4.0,5.0,t); ball(R,(0.0,0,0.2),0.3*b+0.001,RED,em=(0.4,0.0,0.0))
    for i in range(2): box(R,(-0.2+i*0.4,1.3*b+0.01,0.3),(0.28*b+0.001,0.04,0.02),RED,M=rotmat((0,0,1),0.7 if i==0 else -0.7))
    return finish(R,bloom=0.1)
def scene3(t):  # espejo con bordes demasiado planos; barra 10x tolerancia
    lg(); CAM(); R=sky((20,28,60),(50,60,110),seed=5)
    for i in range(21):
        x=-2.6+i*0.26; y=0.0-0.0*0+ -0.12*(x/2.6)**2*3.0+1.0
        flat=sstep(2.0,4.0,t)*max(0.0,abs(x)-1.6)/1.0*0.12
        box(R,(x,y+flat,0.0),(0.12,0.1,0.1),STEEL)
        if flat>0.03: box(R,(x,y+flat*0.5,0.2),(0.03,0.5*flat,0.03),RED)
    box(R,(-2.4+0.2*sstep(4.5,5,t),-1.8,0.1),(0.2*sstep(4.5,5,t)+0.01,0.12,0.05),(0.5,0.9,0.5))
    box(R,(-2.4+1.0*sstep(5.2,8,t),-2.4,0.1),(1.0*sstep(5.2,8,t)+0.01,0.12,0.05),RED)
    return finish(R,bloom=0.1)
def scene4(t):  # instrumento de medicion con lente desplazada 1.3 mm
    lg(); CAM(); R=sky((25,28,50),(55,60,90),seed=6)
    box(R,(0,0,0),(3.0,0.45,0.3),(0.35,0.38,0.45))
    box(R,(-1.2,0,0.4),(0.07,0.7,0.1),(0.7,0.9,1.0)); 
    sh=0.35*sstep(2.5,5,t); box(R,(0.5+sh,0,0.4),(0.07,0.7,0.1),(0.7,0.9,1.0))
    box(R,(0.5,0,0.5),(0.02,1.1,0.02),(0.4,0.8,0.4)) if sh<0.01 else None
    if sh>0.01: box(R,(0.5+sh/2,-1.1,0.4),(sh/2+0.01,0.03,0.03),RED); box(R,(0.5,0.9,0.5),(0.02,0.4,0.02),(0.4,0.8,0.4)); box(R,(0.5+sh,0.9,0.5),(0.02,0.4,0.02),RED)
    return finish(R,bloom=0.1)
def glasses(R,x,y,s,a):
    for sx in (-1,1):
        for k in range(14):
            ang=k/14*2*math.pi; ball(R,(x+sx*0.8*s+0.5*s*math.cos(ang),y+0.5*s*math.sin(ang),0.5),0.06*s*a+0.001,(1.0,0.85,0.3),em=(0.4,0.3,0.0))
    box(R,(x,y+0.1*s,0.5),(0.35*s*a+0.001,0.04*s,0.04*s),(1.0,0.85,0.3),em=(0.4,0.3,0.0))
def scene5(t):  # astronauta instala anteojos (COSTAR)
    lg(); CAM(); R=sky((8,8,28),(25,25,70),seed=7); earth(R)
    hubble(R,0.0,0.3,1.6,0.0)
    a=sstep(2.0,5.0,t); astronaut(R,(-2.4+1.0*sstep(0.5,3,t),-0.8,0.8),1.0,arm_up=sstep(2,3,t))
    glasses(R,0.0,0.3,1.0*a,a)
    return finish(R,bloom=0.1)
def scene6(t):  # estrella borrosa se vuelve nitida; COSTAR se retira
    lg(); CAM(); R=sky((8,8,28),(25,25,70),seed=8)
    u=sstep(1.0,4.0,t)
    for i,(x,y) in enumerate(((-1.8,2.0),(0.2,0.6),(1.8,2.2),(-1.0,-1.2),(1.9,-0.8))):
        blob(R,x,y,(1.6-1.4*u)+0.001,0.5*(1-0.5*u)); ball(R,(x,y,0.3),0.1*u+0.001,(1,1,1),em=(0.8,0.8,0.8))
    c=sstep(6,9,t); glasses(R,0.0,-3.0,0.7*(1-c),1-c)
    return finish(R,bloom=0.12)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
