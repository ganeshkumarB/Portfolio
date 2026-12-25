exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/base.py').read())
_m=mas
def mas(n,x,y,z=0,rz=0,s=1.32,g=None): return _m(n,x,y,z,rz,s,g)
def fire(g,x,y,z,s=1):
    e=grp((x,y,z),(0,0,0),s,g); [stone(e,.42*math.cos(t),.42*math.sin(t),-.05,.16,.24,.2,'9a94b2',t+pi/2) for t in [i*pi/4 for i in range(8)]]; [beam(e,(.3*math.cos(t),.3*math.sin(t),.05),(0,0,.32),.06,'WOODV') for t in (0,1.26,2.5,3.8,5)]; [cyl(e,a,b_,.12,r_,h,c_,.01,.02,**nb) for a,b_,r_,h,c_ in ((0,0,.22,.85,'F2'),(.13,-.08,.14,.55,'F3'),(-.12,-.1,.13,.48,'F3'),(0,-.16,.1,.36,'F4'))]
def toys(g,x,y,z): box(g,x,y,z,1.0,.7,.45,'WOODH',.05,(0,0,.2),0); [ball(g,x-.28+.28*k,y+.05*(k%2),z+.55,.19,c_,**nb) for k,c_ in enumerate(('CORAL','STEELB','YEL2'))]
def tramp(g,x,y,z,r_=.95): cyl(g,x,y,z+.30,r_,.08,'SLATE',r_,.02,**nb); tube(g,[(x+r_*math.cos(t),y+r_*math.sin(t),z+.36) for t in [i*pi/8 for i in range(16)]],.085,'STEELB',True); [cyl(g,x+.9*r_*math.cos(t),y+.9*r_*math.sin(t),z,.05,.32,'STEEL',.05,.01,**nb) for t in (0,1.05,2.1,3.14,4.2,5.2)]
def pots(g,x,y,z): [(cyl(g,x+k*.36,y+.1*(k%2),z,.16,.25,'WHT',.17,.02,**nb),cyl(g,x+k*.36,y+.1*(k%2),z+.24,.15,.03,c_,.15,.005,**nb)) for k,c_ in enumerate(('CORAL','YEL2','GRN2'))]
def pond(g,x,y,r_=.75): cyl(g,x,y,-.02,r_,.07,'WATER',r_,.01,**nb); cyl(g,x,y,.03,r_*.6,.03,'WATER2',r_*.6,.005,**nb); [pebble(g,x+r_*1.05*math.cos(t),y+r_*1.05*math.sin(t),.0,.15+.04*(k%3)) for k,t in enumerate([i*2*pi/13 for i in range(13)])]
def tent(g,x,y,z,s=1,c='CANV'):
    e=grp((x,y,z),(0,0,0),s,g); vs=[(-.95,-.8,0),(.95,-.8,0),(0,-.8,1.5),(-.95,.8,0),(.95,.8,0),(0,.8,1.5)]; me=D.meshes.new('t'); me.from_pydata(vs,[],[(0,2,5,3),(1,4,5,2),(3,5,4)]); o=D.objects.new('t',me); S.collection.objects.link(o); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.07; fin(o,c,e,0,0); [beam(e,(a*1.0,-.82,-.02),(-a*.08,-.82,1.62),.05,'WOODV') for a in (-1,1)]
def charts(g,x,y,z): [box(g,x+k*.30,y,z,.24,.24,h,c_,.04,**nb) for k,(h,c_) in enumerate(((.4,'CORAL'),(.7,'YEL2'),(.55,'GRN2'),(1.0,'STEELB')))]
def bookpile(g,x,y,z): [box(g,x+.05*math.sin(k*2),y,z+k*.17,.75,.55,.16,c_,.03,(0,0,.25*math.sin(k*1.7)),0) for k,c_ in enumerate(('TILEB','CORAL','SAGE','GOLD','VIOL'))]
def bed(g,x,y,z,s=1,rz=0): q=grp((x,y,z),(0,0,rz),s,g); box(q,0,0,0,1.7,2.0,.36,'WOODH',.05,**nb); box(q,0,.95,0,1.8,.14,1.15,'WOODV',.05,**nb); box(q,0,-.02,.34,1.56,1.86,.24,'WHT',.1,**nb); box(q,0,-.5,.52,1.62,1.0,.28,'SOFA2',.13,**nb); return q
def portal(g,x,y,z): tube(g,[(x+.9*math.cos(t),y,z+1.0+.98*math.sin(t)) for t in [i*pi/8 for i in range(16)]],.09,'CYAN',True,1,.9)
def planets(g,x,y,z): cyl(g,x,y,z,.04,1.0,'SLATE',.04,.01,**nb); ball(g,x,y,z+1.2,.34,'CORAL',**nb); tube(g,[(x+.55*math.cos(t),y+.45*math.sin(t),z+1.2+.12*math.sin(t)) for t in [i*pi/8 for i in range(16)]],.035,'GOLD',True)
