"""EP001 V3.3: size gestures and a 24 second dance with a held light."""
from pathlib import Path
import math,sys
import bpy
from mathutils import Vector, Quaternion
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
s=bpy.context.scene;o=s.objects;F=6
def fr(t): return round(t*F)+1
def smooth(x):
    x=max(0,min(1,x));return x*x*(3-2*x)
def env(t,a,b,k=.24):return smooth((t-a)/k)*(1-smooth((t-b)/k))
def track(t,points):
    for (a,p),(b,q) in zip(points,points[1:]):
        if t<=b:
            return Vector(p).lerp(Vector(q),smooth((t-a)/(b-a)))
    return Vector(points[-1][1])
def key(obj,p,val,f):
    setattr(obj,p,val);obj.keyframe_insert(data_path=p,frame=f,group='V3.3 choreography')
def cam(name,p,target,lens):
    d=bpy.data.cameras.new(name); d.lens=lens
    x=bpy.data.objects.new(name,d);s.collection.objects.link(x)
    x.location=p;x.rotation_euler=(Vector(target)-x.location).to_track_quat('-Z','Y').to_euler()
    return x
def cut(t,c,name):s.timeline_markers.new(name,frame=fr(t)).camera=c
orig=s.camera
master=next(x.camera for x in s.timeline_markers if x.name.startswith('03 ·'))
gesture=cam('Size gesture · hands and face',(1.04,-6.27,2.02),(-2.04,-3.93,1.20),33)
dance=cam('Dance · duo and the wall',(6.14,-6.73,3.34),(.05,.20,1.51),25)
closing=cam('Closing · speaks to viewer',(1.07,-6.25,2.02),(-2.02,-3.93,1.21),35)
for m in list(s.timeline_markers):
    if m.frame>=fr(55):s.timeline_markers.remove(m)
cut(21.84,gesture,'Small shadow · reaction close');cut(24.52,master,'Hold the small shadow')
cut(46,gesture,'Small · hands close');cut(48.27,master,'Same comparison')
cut(51.70,gesture,'Large · both arms open');cut(54.05,master,'Hold the large shadow')
cut(55,dance,'Song · near')
cut(63,dance,'Song · far')
cut(71,dance,'Song · repeat')
cut(81.5,closing,'Pause complete · look to the viewer')
cut(86.05,dance,'Closing · paw and shadow')
boy=o['Child · planted stance'];face=o['Child · gaze'];dog=o['Puppy · travel']
arms={i:o[f'Child · arm {i}'] for i in (-1,1)}
armrest={i:Vector((i*.30,0,1.19)) for i in (-1,1)}
hand={i:o[f'Child hand {i}'] for i in (-1,1)}
def pose_arm(i,target,f):
    d=Vector(target)-armrest[i]
    v=d.to_track_quat('-Z','Y').to_euler()
    key(arms[i],'rotation_euler',v,f)
    key(hand[i],'location',(0,-.012,-max(.34,min(.505,d.length))),f)
def gestures(f,t,big,small,bop=0):
    for i in (-1,1):
        st=Vector((i*.37,-.056, .747+bop*.05))
        st=st.lerp(Vector((i*.735,-.120,1.28+bop*.073)),big)
        st=st.lerp(Vector((i*.115,-.403,1.105+bop*.024)),small)
        pose_arm(i,st,f)
def talk(f,t,strength):
    key(o['Child smile proxy'],'scale',(.080,.026,.027+.024*strength*math.sin(t*10.5)**2),f)
    key(face,'rotation_euler',(.048+.071*strength*math.sin(t*6),.027*math.sin(t*2),-.117),f)
def speech_original():
    for a,b,typ in ((21.6667,24.5,'small'),(45.0,48.33,'small'),(50.45,54.0,'big')):
        for f in range(fr(a),fr(b)):
            t=(f-1)/F
            large=env(t,51.63,53.35,.28) if typ=='big' else 0
            small=(env(t,22.72,24.03,.25) if t<30 else env(t,46.9,47.88,.21)) if typ=='small' else 0
            show=max(large,small)
            key(boy,'rotation_euler',(0,0,1.13+.23*(1-show)),f)
            gestures(f,t,large,small)
            talk(f,t,env(t,a+.16,b-.22))
speech_original()
near=(-.30,-1.48,0);far=(-.30,1.35,0)
route=[(55,near),(63.13,near),(65.03,far),(71.08,far),(72.95,near),(75.12,near),(77.08,far),(82.04,far),(85.85,(-.33,-1.08,0)),(89.5,(-.33,-1.08,0))]
pupils=o['Puppy · gaze'];body=o['Puppy · body and bow'];tail=o['Puppy · wag']
s.frame_end=537
by=1.28;dy=2.26
for f in range(fr(55),538):
    t=(f-1)/F
    beat=2*(t-55); wave=math.sin(beat*math.pi); bounce=.50+.50*math.sin(beat*math.tau+.22)
    grooving=smooth((t-55)/.40)*(1-smooth((t-78.45)/.55))
    back=track(t,route)
    speedvec=track(t+.11,route)-track(t-.11,route)
    moving=min(1,speedvec.length/.15)
    tx=math.atan2(speedvec.x,-speedvec.y) if speedvec.length>.018 else 2.23+.14*wave*grooving
    dy+=math.atan2(math.sin(tx-dy),math.cos(tx-dy))*(.48 if moving>.1 else .26)
    back.x+=.071*wave*grooving*(1-moving)
    key(dog,'location',back,f);key(dog,'rotation_euler',(0,0,dy),f)
    bow=env(t,78.49,79.55,.31)
    key(body,'rotation_euler',(.21*bow, .085*grooving*wave,0),f)
    key(body,'location',(0,0,.63+.057*grooving*bounce-.052*bow),f)
    key(pupils,'rotation_euler',(-.085+.16*grooving*math.sin(beat*math.pi+.55)+.23*bow,0,.09*grooving*wave),f)
    key(tail,'rotation_euler',(0,0,.57*grooving*math.sin(beat*math.tau/1.5)+.35*(1-grooving)*math.sin(t*14)),f)
    salute=env(t,86.64,88.64,.35)
    for i in (-1,1):
        key(o[f'Puppy · ear {i}'],'rotation_euler',(.17*grooving*math.sin(beat*math.tau*.5+i),i*.18*grooving*bounce,0),f)
        for j in (-1,1):
            obj=o[f'Puppy · leg {i} {j}'];p=(i*.28,j*.35,.52)
            phi=math.pi*beat+(0 if i==j else math.pi)
            tap=max(0,math.sin(phi))
            lift=tap*(.137 if j<0 else .087)*max(grooving,moving)
            swing=-.115*math.cos(phi)*moving
            sal=salute if i==-1 and j==-1 else 0
            key(obj,'location',(p[0],p[1]+swing-.13*sal,p[2]+lift+.135*sal),f)
            key(obj,'rotation_euler',(-1.19*sal,0,0),f)
    bx=-2.24+.145*wave*grooving
    key(boy,'location',(bx,-3.92,.016*grooving*bounce),f)
    key(boy,'rotation_euler',(0,-.042*grooving*wave,1.16+.22*grooving*wave),f)
    large=max(env(t,56.85,62.48,.28),env(t,72.72,74.42,.26),env(t,83.70,85.25,.34))
    small=max(env(t,65.12,70.54,.26),env(t,77.12,78.64,.25),env(t,86.13,87.43,.27))
    # Rhythm is visible in shifts and taps without jumping the center of mass.
    for i in (-1,1):
        lift=max(0,i*wave)*.097*grooving
        shoe=o[f'Child shoe {i}'];leg=o[f'Child leg {i}']
        key(shoe,'location',(i*(.17+.037*grooving),-.105+.052*i*wave*grooving,.13+lift),f)
        key(leg,'location',(i*.174,0,.39+.46*lift),f)
        key(leg,'rotation_euler',(0, .12*i*wave*grooving,0),f)
    gestures(f,t,large,small,bounce*grooving)
    talk(f,t,max(.66*grooving,env(t,81.75,88.62,.20)))
s.frame_set(1)
s.cycles.samples=5
s.render.filepath='//frames/patch_'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Pipole_EP001_Animatic_V3_3.blend'),compress=True)
if '--blend-only' in sys.argv:
    sys.exit(0)
# Only changed shots are rebuilt; the earlier footage stays frame-identical.
for a,b in ((fr(21.6667),fr(24.52)-1),(fr(45),fr(54.05)-1),(fr(55),537)):
    for f in range(a,b+1):
        s.frame_set(f);s.render.filepath=str(out/'frames'/f'patch_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
