from scenes_base import *
BRONZE=(0.8,0.55,0.25); SEA=(0.1,0.35,0.6); SKIN=(0.88,0.7,0.58); GOLD=(1.0,0.8,0.2); ROCK=(0.45,0.42,0.4)
def CAM(): set_cam((0,0,10.5),(0,0,0))
def gear(R,x,y,r,ang,teeth=14,col=BRONZE,z=0.3,em=None):
    M0=rotmat((1,0,0),math.pi/2)
    R.mesh(cylinder(r,0.15,16).transformed(M0,(x,y,z)),color=col,emissive=em or (0,0,0))
    for i in range(teeth):
        a=ang+i*2*math.pi/teeth; box(R,(x+(r+0.06)*math.cos(a),y+(r+0.06)*math.sin(a),z),(0.1*r+0.02,0.1*r+0.02,0.07),col,em=em,M=rotmat((0,0,1),a))
    ball(R,(x,y,z+0.1),0.15*r,(0.2,0.15,0.1))
def scene1(t):  # engranajes + eclipse
    lg(); CAM(); R=sky((10,10,35),(30,25,70),seed=1)
    gear(R,-0.8,-0.8,1.3,t*0.5,16); gear(R,1.2,0.4,0.9,-t*0.5*1.44,11); gear(R,-0.2,1.8,0.6,t*0.5*2.1,8)
    ball(R,(1.8,2.8,-0.5),0.8,(1.0,0.85,0.4),em=(0.6,0.4,0.0)); e=sstep(3,8,t)
    ball(R,(1.8-1.6*(1-e),2.8,-0.2),0.8,(0.15,0.15,0.2))
    return finish(R,bloom=0.1)
def scene2(t):  # buzos y naufragio
    lg(); CAM(); R=sky((10,60,110),(15,80,140),seed=2)
    box(R,(0,-3.4,-0.3),(3.4,0.3,0.6),(0.7,0.65,0.45))
    box(R,(-0.8,-2.6,0.0),(1.6,0.25,0.4),(0.4,0.28,0.15),M=rotmat((0,0,1),0.1)); 
    for i in range(5): box(R,(-1.8+i*0.7,-2.0,0.0),(0.05,0.5-0.05*i,0.05),(0.45,0.3,0.15),M=rotmat((0,0,1),0.1))
    dy=lerp(2.5,-2.2,sstep(0.5,5,t))
    box(R,(1.6,dy,0.3),(0.14,0.35,0.1),(0.9,0.5,0.1)); ball(R,(1.6,dy+0.5,0.3),0.16,SKIN); box(R,(1.6,dy+0.55,0.45),(0.1,0.06,0.03),(0.7,0.9,1.0))
    for k in range(8): ball(R,(1.6+0.15*math.sin(t*3+k),dy+0.8+(t*0.9+k*0.4)%3.0,0.3),0.06,(0.8,0.95,1.0))
    return finish(R,bloom=0.08)
def scene3(t):  # roca con engranaje
    lg(); CAM(); R=sky((40,35,30),(80,70,60),seed=3)
    box(R,(0,0,0.0),(2.0,1.4,0.5),ROCK,M=rotmat((0,0,1),0.1))
    a=sstep(1.5,5.0,t)
    gear(R,0.3,0.1,1.0*a+0.01,0.0,12,col=BRONZE,z=0.6)
    for k in range(4): box(R,(-1.2+k*0.8,-1.6,0.1),(0.2,0.08,0.1),(0.5,0.47,0.44))
    return finish(R,bloom=0.1)
def scene4(t):  # radiografia: 30 engranajes
    lg(); CAM(); R=sky((5,15,35),(10,30,60),seed=4)
    n=int(sstep(0.5,6,t)*30)
    import random
    rnd=random.Random(7)
    for i in range(30):
        x=-2.4+(i%6)*0.95; y=2.4-(i//6)*1.1; r=0.32+0.08*(i%3)
        if i<n: gear(R,x,y,r,t*(0.6 if i%2 else -0.6),9,col=(0.4,0.8,1.0),em=(0.1,0.3,0.5))
    return finish(R,bloom=0.15)
def scene5(t):  # manivela y diales
    lg(); CAM(); R=sky((25,20,50),(60,45,90),seed=5)
    box(R,(0,0,-0.2),(2.4,3.0,0.2),(0.5,0.35,0.15))
    c=sstep(0.5,2,t); ang=sstep(1.5,9,t)*math.pi*4
    box(R,(2.8,-1.0,0.3),(0.12,0.12,0.12),(0.7,0.7,0.75)); box(R,(2.8+0.5*math.cos(ang),-1.0+0.5*math.sin(ang),0.3),(0.5,0.05,0.05),(0.7,0.7,0.75),M=rotmat((0,0,1),ang))
    gear(R,-0.8,1.2,0.8,ang*0.3,12); gear(R,0.9,0.1,0.65,-ang*0.4,10); gear(R,-0.6,-1.5,0.7,ang*0.3,11)
    ball(R,(1.0,1.8,0.6),0.25,(1.0,0.85,0.4),em=(0.5,0.4,0.0)); ball(R,(0.4,1.8,0.6),0.18,(0.85,0.85,0.9))
    # espiral
    for k in range(30):
        a=k*0.45+ang*0.2; r=0.1+0.04*k; ball(R,(0.8+r*math.cos(a)*0.6,-1.3+r*math.sin(a)*0.6,0.5),0.04,(1,0.5,0.4))
    return finish(R,bloom=0.1)
def scene6(t):  # siglo II a.C. -> hoy, museo
    lg(); CAM(); R=sky((25,20,50),(60,45,90),seed=6)
    box(R,(0,0,0),(3.0*sstep(0.3,4,t)+0.01,0.05,0.05),(0.7,0.7,0.85))
    for x,c in ((-2.8,GOLD),(2.8,(0.4,0.8,1.0))):
        if (x<0 and t>0.5) or (x>0 and t>4): ball(R,(x,0,0.2),0.3,c,em=(0.3,0.25,0.0))
    k=sstep(4.5,6.5,t)
    gear(R,0.0,2.0,0.9*k+0.01,t*0.6,14)
    for i in range(4): box(R,(-1.2+i*0.8,-2.2,0.0),(0.12,1.0*k+0.01,0.12),(0.9,0.88,0.8))
    box(R,(0,-1.0,0.0),(1.5,0.12,0.15),(0.9,0.88,0.8))
    return finish(R,bloom=0.1)
SCENES=[(scene1,10.0),(scene2,10.0),(scene3,10.0),(scene4,10.0),(scene5,10.0),(scene6,10.0),(scene7,5.0)]
