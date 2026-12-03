from scenes_base import *
CON=(0.62,0.6,0.56); WH=(0.97,0.97,0.93); ORA=(1.0,0.5,0.1)

def slab(R,c,w=1.5,h=1.3,col=CON): box(R,c,(w,h,0.4),col)

def scene1(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky((70,110,180),(230,200,160),seed=11)
    box(R,(0,-3.4,0),(3.2,0.5,1.0),(0.7,0.6,0.5))
    cyl(R,(0,-1.7,0),1.9,0.9,(0.78,0.7,0.6))
    ball(R,(0,-0.8,0),1.9,(0.82,0.75,0.65))
    for i in range(6): cyl(R,(-1.5+i*0.6,-2.2,1.5),0.16,1.0,(0.9,0.85,0.78))
    box(R,(0,-1.0,1.6),(1.9,0.12,0.35),(0.75,0.68,0.6))
    R.billboard((0,1.2,-1),5.0,(255,220,140),True,0.25+0.1*math.sin(t*2))
    return finish(R,bloom=0.15)

def scene2(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    slab(R,(0,0,0),1.9,2.2)
    pts=[(-1.2,1.4),(0.5,1.7),(1.3,0.6),(-0.5,0.5),(-1.4,-0.4),(0.2,-0.3),(1.2,-1.2),(-0.7,-1.4),(0.6,-1.8),(-0.2,1.0)]
    for i,(x,y) in enumerate(pts): ball(R,(x,y,0.42),0.14+0.04*(i%3),WH,em=(0.1,0.1,0.1))
    p=0.5+0.5*math.sin(t*3)
    ring_r=0.6+0.1*p
    for k in range(24):
        a=2*math.pi*k/24; R.billboard((0.5+math.cos(a)*ring_r,1.7+math.sin(a)*ring_r,0.7),0.08,(255,200,60),True,0.9*sstep(1,2,t))
    return finish(R,bloom=0.12)

def scene3(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    slab(R,(1.1,-0.2,0),1.2,1.6)
    for (x,y) in ((0.6,0.5),(1.5,0.1),(1.0,-0.7),(1.6,-1.0)): ball(R,(x,y,0.42),0.13,WH)
    # cientifico con bata
    sx=-1.6; box(R,(sx,-1.0,0),(0.35,0.7,0.22),(0.95,0.95,1.0)); ball(R,(sx,0.0,0),0.28,(0.8,0.6,0.45))
    box(R,(sx-0.15,-2.2,0),(0.12,0.5,0.14),(0.2,0.2,0.3)); box(R,(sx+0.15,-2.2,0),(0.12,0.5,0.14),(0.2,0.2,0.3))
    box(R,(sx+0.55,-0.8,0.1),(0.35,0.08,0.1),(0.95,0.95,1.0))
    f=sstep(1,6,t)
    sy=lerp(1.0,-1.0,f); 
    for k in range(10): R.billboard((1.1+0.0,sy,0.8),0.0+1.0-k*0.0,(80,255,160),True,0.0)
    R.billboard((1.1,sy,0.6),1.2,(80,255,160),True,0.35)
    box(R,(1.1,sy,0.45),(1.25,0.03,0.05),(0.3,1.0,0.6),em=(0.1,0.4,0.2))
    return finish(R,bloom=0.15)

def scene4(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    cyl(R,(0,-2.0,0),1.6,1.0,(0.35,0.35,0.4))
    R.billboard((0,-1.2,0.8),3.4,(255,120,30),True,0.55+0.1*math.sin(t*6))
    for i in range(22):
        a=i*1.7; f=((t*0.5+i/22.0)%1.0)
        R.billboard((math.sin(a)*1.2*(1-f*0.3),-1.0+f*4.0,0.8),0.2+0.15*f,(255,90+int(60*f),20),True,0.8*(1-f))
    for k in range(5):
        y=lerp(3.2,-0.9,sstep(0.5+k*1.2,2.5+k*1.2,t))
        ball(R,(-0.8+k*0.4,y,0.4),0.16,WH)
    return finish(R,bloom=0.2)

def crack(R,c,w,h,open_f):
    box(R,(c[0],c[1],0.42),(max(0.01,0.07*open_f),h/2,0.03),(0.05,0.05,0.07))

def scene5(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    slab(R,(0,0,0),1.6,2.4)
    f=sstep(3.0,9.0,t)
    box(R,(0,0,0.42),(0.07,2.2,0.03),(0.05,0.05,0.07))
    n=int(30*f)
    for i in range(n):
        y=-2.1+i*(4.2/30); ball(R,(0.0+0.03*math.sin(i*2.1),y,0.45),0.1,WH,em=(0.15,0.15,0.15))
    for i in range(8):
        ff=((t*0.6+i/8.0)%1.0); R.billboard((0.0,2.4-ff*4.6,0.7),0.16,(90,170,255),True,0.8*(1-0.7*f))
    return finish(R,bloom=0.12)

def scene6(t):
    lg(); set_cam((0,0,11),(0,0,0)); R=sky()
    for xc,heal in ((-1.5,True),(1.5,False)):
        slab(R,(xc,0.0,0),0.95,2.2)
        f=sstep(1.0,6.0,t) if heal else 0.0
        box(R,(xc,0,0.42),(0.05,2.0,0.03),(0.05,0.05,0.07))
        for i in range(int(24*f)): ball(R,(xc,-1.9+i*(3.8/24),0.45),0.08,WH)
        flow=1.0-(0.95*sstep(5.0,6.5,t) if heal else 0.0)
        for i in range(8):
            ff=((t*0.6+i/8.0)%1.0); R.billboard((xc,2.4-ff*4.6,0.7),0.14,(90,170,255),True,0.8*flow)
    box(R,(0,0,-0.5),(0.03,3.0,0.1),(0.8,0.8,0.9))
    return finish(R,bloom=0.1)

SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
