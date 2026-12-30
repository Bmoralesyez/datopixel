from scenes_base import *
FOAM=(1.0,0.45,0.6); PLATE=(0.12,0.12,0.16); UP=(0.9,0.9,0.95)

def shoe(R,x,y,s=1.0,foam_h=0.35,plate=True,glow=0.0,tilt=0.0):
    fh=foam_h*s
    box(R,(x,y,0),(1.3*s,fh,0.5*s),FOAM,em=(0.25*glow,0.08*glow,0.12*glow))
    if plate: box(R,(x+0.1*s,y+fh*0.2,0.55*s),(1.15*s,0.05*s,0.45*s),PLATE)
    box(R,(x-0.3*s,y+fh+0.35*s,0),(0.8*s,0.35*s,0.45*s),UP)
    box(R,(x+0.75*s,y+fh+0.15*s,0),(0.5*s,0.15*s,0.42*s),UP)

def scene1(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((10,14,36),(40,26,70))
    b=abs(math.sin(t*2.2))
    shoe(R,0,-0.6+1.0*b,1.5,foam_h=0.35-0.12*(1-b),glow=b)
    for i in range(16):
        f=((t*0.6+i/16.0)%1.0)
        hazy(R,(-2.0+i*0.27,-3.6+0.3*math.sin(t*3+i),0.3),0.2,(255,200,120),0.5)
    for k in range(8):
        a=sstep(1.0+k*0.8,2.0+k*0.8,t)
        hazy(R,(2.0,2.2-k*0.1,0.4),0.35+0.25*a,(255,230,120),0.8*a*(0.5+0.5*math.sin(t*4+k)))
    box(R,(0,-4.2,0),(3.0,0.2,0.8),(0.25,0.25,0.3))
    return finish(R,bloom=0.18)

def scene2(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((8,16,34),(24,30,60))
    ph=(t*0.5)%1.0
    drop=abs(math.cos(math.pi*ph))  # 1 arriba, 0 en el suelo
    H=3.0*drop
    comp=0.0 if drop>0.08 else 0.12
    box(R,(0,-2.6,0),(1.6,0.45-comp,0.8),FOAM,em=(0.2,0.06,0.1))
    box(R,(0,-3.3,0),(2.0,0.2,0.9),(0.2,0.2,0.25))
    ball(R,(0,-2.0+H,0),0.4,(0.95,0.95,1.0))
    # barra 87 %
    box(R,(2.4,-1.5,0),(0.25,1.8*sstep(0.5,3,t),0.2),(0.3,0.9,0.5),em=(0.05,0.2,0.1))
    box(R,(2.4,-3.3,0),(0.3,0.04,0.25),(0.4,0.4,0.45))
    box(R,(2.4,0.0,0),(0.3,0.03,0.25),(1,1,1))
    for k in range(10):
        hazy(R,(-2.4,-2.8+k*0.55,0.3),0.14,(255,160,190),0.6*sstep(0.5+k*0.3,1.0+k*0.3,t))
    return finish(R,bloom=0.15)

def scene3(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((10,10,30),(30,20,56))
    a=sstep(0.8,4.5,t)
    hF=3.8*a
    box(R,(-1.2,-4.0+hF,0),(0.8,hF,0.6),FOAM,em=(0.25,0.08,0.12))
    box(R,(1.2,-4.0+0.04,0),(0.8,0.04,0.6),(0.55,0.55,0.8))
    hazy(R,(1.2,-3.7,0.7),0.7,(160,160,255),0.3+0.2*math.sin(t*4))
    for k in range(8):
        b=sstep(5+k*0.3,6+k*0.3,t)
        hazy(R,(-1.2,0.2+k*0.38,0.8),0.3,(255,200,220),0.7*b)
    ball(R,(-1.2,0.2+3.8*a,0.8),0.0001,(1,1,1))
    return finish(R,bloom=0.16)

def scene4(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((8,14,34),(30,24,58))
    # zapato blando (arriba) vs rigido (abajo): cadena de bolas
    cy=0.0
    for row,(y0,rigid) in enumerate(((2.2,False),(-1.6,True))):
        for i in range(14):
            x=-2.2+i*0.34
            bend=0.0 if rigid else 0.55*math.sin(t*2.0)*((i/13.0)**2)*1.0
            y=y0-bend*1.2*((i-2)/11.0 if i>2 else 0)
            ball(R,(x,y,0),0.17,(0.9,0.9,0.95) if not rigid else (0.35,0.6,1.0))
        hazy(R,(-2.2,y0,0.4),0.5,(120,200,255),0.4)
    # pantorrilla (esfuerzo)
    e=0.5+0.5*math.sin(t*2.0)
    box(R,(-2.0,3.7,0),(0.28,0.5+0.35*e,0.28),(0.9,0.35,0.3),em=(0.3*e,0.05,0.05))
    box(R,(-2.0,-0.1,0),(0.28,0.5,0.28),(0.3,0.8,0.5))
    return finish(R,bloom=0.14)

def scene5(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((10,12,32),(34,28,64))
    # reloj
    for k in range(24):
        a=2*math.pi*k/24
        ball(R,(1.9*math.sin(a),1.9*math.cos(a)+1.8,0),0.09,(0.8,0.85,1))
    ha=t*0.8
    for j in range(1,7):
        ball(R,(0.27*j*math.sin(ha),1.8+0.27*j*math.cos(ha),0.2),0.09,(1,0.8,0.3))
    # barra de 24 tramos (10 min c/u)
    for k in range(24):
        lit=(k==23) and t>3.0
        col=(0.3,0.9,0.5) if lit else (0.35,0.38,0.5)
        em=(0.1,0.4,0.2) if lit else None
        box(R,(-2.3+k*0.2,-2.6,0),(0.08,0.35 if not lit else 0.6,0.2),col,em=em)
    hazy(R,(2.3,-2.6,0.5),1.0*sstep(3,3.5,t),(120,255,170),0.5*sstep(3,3.5,t))
    return finish(R,bloom=0.15)

def scene6(t):
    lg(); set_cam((0,0,10.5),(0,0,0)); R=sky((8,12,30),(28,24,54))
    # suela maxima 40 mm: regla luminosa
    for i in range(20):
        hazy(R,(-2.4+i*0.25,1.5,0.3),0.12,(255,220,100),0.8)
    shoe(R,0,0.0,1.3,foam_h=0.5)
    # 1 placa ok (verde) / 2 placas (rojo)
    ok=0.5+0.5*math.sin(t*1.5)
    box(R,(-1.6,-2.8,0),(0.55,0.06,0.4),PLATE); ball(R,(-1.6,-2.2,0),0.22,(0.3,0.9,0.5),em=(0.1,0.4,0.2))
    box(R,(1.2,-2.8,0),(0.55,0.06,0.4),PLATE); box(R,(1.2,-2.55,0),(0.55,0.06,0.4),PLATE)
    ball(R,(1.2,-2.0,0),0.22,(0.95,0.2,0.2),em=(0.5,0.05,0.05)*1 if False else (0.4,0.05,0.05))
    hazy(R,(-1.6,-2.2,0.5),0.8,(120,255,170),0.3+0.3*ok)
    hazy(R,(1.2,-2.0,0.5),0.8,(255,90,90),0.3+0.3*(1-ok))
    return finish(R,bloom=0.15)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
