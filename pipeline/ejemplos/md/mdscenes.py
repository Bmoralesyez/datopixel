from scenes_base import *
GRASS=(0.2,0.55,0.25); WHITE=(0.95,0.95,0.97); CEL=(0.45,0.75,0.95); RED=(0.85,0.15,0.2); SKIN=(0.88,0.7,0.58); GOLD=(1.0,0.8,0.2)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def pitch(R,y=-3.0):
    box(R,(0,y-0.3,-0.3),(3.4,0.3,0.6),GRASS)
    for i in range(7): box(R,(-3.0+i,y+0.0,-0.28),(0.35,0.01,0.55),(0.25,0.6,0.28))
def goal(R,x=2.6,y=-3.0):
    box(R,(x,y+0.9,0.0),(0.04,0.9,0.04),WHITE); box(R,(x-0.7,y+1.8,0.0),(0.7,0.04,0.04),WHITE); box(R,(x-0.7,y+0.9,-0.1),(0.7,0.9,0.02),(0.8,0.8,0.85))
def man(R,x,y,s,col,col2=None,run=0.0,arm_up=0.0):
    box(R,(x,y+0.8*s,0.2),(0.14*s,0.38*s,0.1*s),col)
    if col2: 
        for k in (-0.2,0.0,0.2): box(R,(x+k*0.5*s,y+0.8*s,0.3),(0.025*s,0.38*s,0.02*s),col2)
    ball(R,(x,y+1.4*s,0.2),0.16*s,SKIN)
    for k,sg in enumerate((1,-1)):
        a=0.7*math.sin(run+k*math.pi); M=rotmat((0,0,1),a)
        c=np.array([x,y+0.55*s,0.2]); d=M@np.array([0,-0.35*s,0]); box(R,tuple(c+d),(0.05*s,0.35*s,0.05*s),(0.95,0.95,0.95),M=M)
    for sx in (-1,1): box(R,(x+sx*0.2*s,y+1.0*s+0.2*s*arm_up,0.2),(0.04*s,0.28*s,0.04*s),SKIN,M=rotmat((0,0,1),sx*(0.2+1.3*arm_up)))
def scene1(t):  # reloj de 11 segundos
    lg(); CAM(); R=sky((25,50,90),(60,100,150),seed=1); pitch(R)
    ball(R,(0,1.0,0.0),1.2,(0.95,0.95,0.97)); a=sstep(0.5,9.5,t)*2*math.pi*0.92; box(R,(0.5*math.sin(a),1.0+0.5*math.cos(a),1.0),(0.05,0.5,0.03),(0.1,0.1,0.15),M=rotmat((0,0,1),-a))
    man(R,-1.5,-3.0,1.4,CEL,WHITE,run=t*8)
    return finish(R,bloom=0.1)
def scene2(t):  # estadio lleno, dos equipos
    lg(); CAM(); R=sky((25,50,90),(60,100,150),seed=2); pitch(R)
    for r in range(5):
        for i in range(24):
            n=r*24+i; a=sstep(0.3+n*0.03,0.6+n*0.03,t)
            box(R,(-3.0+i*0.26,0.0+r*0.4,-0.1),(0.1*a+0.001,0.12*a+0.001,0.05),(0.6+0.03*(i%5),0.3+0.05*(r%3),0.4))
    man(R,-0.8,-3.0,1.3,CEL,WHITE); man(R,0.8,-3.0,1.3,WHITE,(0.8,0.1,0.1))
    return finish(R,bloom=0.08)
def scene3(t):  # la mano
    lg(); CAM(); R=sky((25,50,90),(60,100,150),seed=3); pitch(R); goal(R,2.3)
    man(R,-1.0,-3.0,1.6,CEL,WHITE,arm_up=sstep(0.5,2,t)); 
    u=sstep(1.5,3.5,t); ball(R,(lerp(-0.5,2.0,u),lerp(0.2,-1.8,u*u)+1.2*math.sin(u*3.14),0.4),0.2,WHITE)
    h=sstep(2,3,t); hazy(R,(-0.7,0.5,0.5),1.6*h+0.001,(255,220,120),0.5*h)
    return finish(R,bloom=0.1)
def scene4(t):  # regate
    lg(); CAM(); R=sky((25,50,90),(60,100,150),seed=4); pitch(R)
    x=lerp(-2.8,1.0,sstep(0.5,9,t)); 
    man(R,x,-3.0,1.5,CEL,WHITE,run=t*9)
    ball(R,(x+0.4,-2.8+0.1*abs(math.sin(t*9)),0.4),0.16,WHITE)
    for i,dx in enumerate((-1.6,-0.7,0.3,1.3)):
        near=sstep(0.5+i*1.9,2.0+i*1.9,t)
        px=dx+0.5*(x-dx>0 and 0)+0.0
        if x>dx+0.2: man(R,dx-0.6*sstep(0,1,(x-dx)),-3.0-0.0,1.4,RED,WHITE,run=t*4)
        else: man(R,dx,-3.0,1.4,RED,WHITE,run=t*3)
    return finish(R,bloom=0.08)
def scene5(t):  # tiron de camiseta, portero y gol
    lg(); CAM(); R=sky((25,50,90),(60,100,150),seed=5); pitch(R); goal(R,2.4)
    x=lerp(-2.0,1.4,sstep(0.5,6,t))
    man(R,x,-3.0,1.6,CEL,WHITE,run=t*9)
    f=sstep(1.5,3,t)*(1-sstep(3,4,t)); man(R,x-1.1,-3.0,1.4,RED,WHITE,arm_up=0.6*f) 
    box(R,(x-0.4,-2.2,0.4),(0.35*f+0.001,0.04,0.03),RED,em=(0.3,0,0))
    gy=-3.0; gx=2.0-0.8*sstep(2,5,t); man(R,gx,gy,1.5,GOLD,None,arm_up=0.5)
    b=sstep(5.5,7,t); ball(R,(lerp(x+0.4,2.6,b),lerp(-2.8,-2.4,b),0.4),0.17,WHITE)
    h=sstep(6.8,7.5,t); hazy(R,(2.3,-2.4,0.5),2.4*h+0.001,(255,230,120),0.6*h)
    return finish(R,bloom=0.1)
def scene6(t):  # 2-1 y gol ingles tardio
    lg(); CAM(); R=sky((25,50,90),(60,100,150),seed=6); pitch(R)
    for i in range(2): 
        a=sstep(0.5+i*0.8,1.2+i*0.8,t); box(R,(-1.2+i*0.5,0.3,0.0),(0.2*a+0.001,0.5*a+0.001,0.05),CEL)
    a=sstep(3.5,4.5,t); box(R,(1.6,-0.1,0.0),(0.2*a+0.001,0.3*a+0.001,0.05),RED)
    m=sstep(5,6,t); ball(R,(0.0,2.6,0.3),0.6*m+0.001,GOLD,em=(0.5,0.4,0.0))
    man(R,0.0,-3.0,1.5,CEL,WHITE,arm_up=sstep(6,7,t))
    return finish(R,bloom=0.1)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
