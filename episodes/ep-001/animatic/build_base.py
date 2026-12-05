"""Editable 63-second scratch animatic for Pipole EP-001 V3."""
import math, sys
from pathlib import Path
import bpy
from mathutils import Vector, Quaternion
A=sys.argv.index('--')
OUT=Path(sys.argv[A+1]).resolve()
REPO=Path(sys.argv[A+2]).resolve()
sys.path.insert(0,str(REPO/'episodes'/'ep-001'))
import build_yard_360 as set_builder

FPS=6
DURATION=63
NEAR=(-.3,-1.48,0)
FAR=(-.3,1.35,0)
DOG=[(0,(-2.72,-1.54,0)),(7.03,(-2.72,-1.54,0)),(9.48,NEAR),
     (12.0,NEAR),(12.29,(-.33,-1.66,0)),(13.25,(-.33,-1.66,0)),
     (17.77,(-.33,-1.66,0)),(21.30,FAR),(34.0,FAR),(38.0,NEAR),
     (43.40,NEAR),(45.90,FAR),(48.60,FAR),(52.10,NEAR),(55.26,NEAR),(56.18,(-.33,-1.08,0)),(63,(-.33,-1.08,0))]
BOY=[(0,(-6.04,-1.03,0)),(.90,(-4.94,-1.13,0)),(2.62,(-3.49,-2.60,0)),
     (4.50,(-1.67,-3.86,0)),(7.17,(-1.67,-3.86,0)),(8.18,(-2.21,-3.97,0)),(63,(-2.21,-3.97,0))]
CUES=((2.20,5.30),(22.0,24.20),(27.10,30.30),(45.30,48.10),(50.70,53.50))

def smooth(u):
    u=max(0,min(1,u));return u*u*(3-2*u)
def pulse(t,a,b,e=.33):return smooth((t-a)/e)*smooth((b-t)/e)
def track(t,points):
    if t<=points[0][0]:return Vector(points[0][1])
    for (a,p),(b,q) in zip(points,points[1:]):
        if t<=b:
            u=(t-a)/(b-a);e=.13
            k=u*u/(2*e*(1-e)) if u<e else 1-(1-u)**2/(2*e*(1-e)) if u>1-e else (u-e/2)/(1-e)
            return Vector(p).lerp(Vector(q),k)
    return Vector(points[-1][1])
def key(o,which,v,f):
    setattr(o,which,v);o.keyframe_insert(data_path=which,frame=f,group="V3 scratch")
def yaw(d):return math.atan2(d.x,-d.y)
def angle(a,b,t):return a+math.atan2(math.sin(b-a),math.cos(b-a))*t
def aim_arm(actor,arm,p,arm_rest):
    rot=Quaternion((0,0,1),actor.rotation_euler.z)
    local=rot.inverted()@(Vector(p)-actor.location)-arm_rest
    if local.length<.001:return (0,0,0)
    return local.to_track_quat('-Z','Y').to_euler()
def foot_offset(t,pose,points,phase,cycle,offset,yaw_now,amp):
    u=t/cycle+phase;k=math.floor(u);local=u-k
    a=(k-phase+.12)*cycle;b=a+cycle
    pa,pb=track(a,points),track(b,points)
    if (pb-pa).length<.044:return Vector((0,0,0))
    def target(at,p):
        v=track(at+.12,points)-track(at-.12,points)
        y=yaw(v) if v.length>.028 else yaw_now
        return p+(Quaternion((0,0,1),y)@offset)
    w=max(0,(local-.58)/.42)
    f=target(a,pa).lerp(target(b,pb),smooth(w))
    c=Quaternion((0,0,1),-yaw_now)@(f-pose)-offset
    c.z=0
    if c.length>.28:c=c.normalized()*.28
    c.z=amp*math.sin(math.pi*w)
    return c

def configure():
    s=set_builder.build()
    # Preview-only simplified clay, preserving the original shadow geometry.
    for m in bpy.data.materials:
        if m.name.startswith('YardPatio.') and m.use_nodes:
            sh=m.node_tree.nodes.get('Principled BSDF')
            for label in ('Base Color','Normal'):
                for li in list(sh.inputs[label].links): m.node_tree.links.remove(li)
            sh.inputs['Base Color'].default_value=m.diffuse_color
    s.render.fps=FPS;s.frame_start=1;s.frame_end=FPS*DURATION
    s.render.resolution_x=512;s.render.resolution_y=288
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
    s.cycles.samples=5;s.cycles.use_adaptive_sampling=False;s.cycles.use_denoising=False
    s.cycles.max_bounces=1;s.cycles.diffuse_bounces=0
    def light(name,p,q,w,size,tint):
        d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=size;d.color=tint
        o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=p;set_builder.base.aim(o,q)
    light('Dusk character fill',(3,-4.7,4.1),(-1,-2.7,1),187,4.1,(.61,.77,1))
    light('Gate fill',(-4.93,-1.04,3.2),(-5.0,-1.3,.7),133,3.9,(.95,.82,.65))
    light('Switch hand fill',(1.35,-6.02,2.55),(-1,-4.1,.6),57,2.3,(1,.81,.61))
    return s

def animate(s):
    o=bpy.data.objects;dog=o['Puppy · travel'];boy=o['Child · planted stance']
    lamp=o['Flashlight'];button=o['Flashlight.Button'];beam=o['Flashlight.Light'].data
    glow=bpy.data.materials['Flashlight.Warm optical glass'].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength']
    bpy.context.view_layer.update()
    at=lamp.matrix_world.translation.copy(); final=lamp.matrix_world.to_euler()
    lamp.parent=None
    swing=o['Child · arm -1'];other=o['Child · arm 1']
    legs={obj.name:obj.location.copy() for obj in s.objects if obj.name.startswith(('Child leg ','Child shoe ','Puppy · leg '))}
    az,bz=1.40,1.00
    hand=o['Child hand -1'];original_arm=swing.location.copy()
    press=at+Vector((0,.025,.119))
    for f in range(1,s.frame_end+1):
        t=(f-1)/FPS
        dp,bp=track(t,DOG),track(t,BOY)
        vd=track(t+.11,DOG)-track(t-.11,DOG);vb=track(t+.12,BOY)-track(t-.12,BOY)
        d=vd.length/.22; b=vb.length/.24
        target=(1.54 if t<7.1 else 2.32) if t<17.72 else (2.75 if t<33.8 else .03 if t<38 else 2.24 if t<43.35 else 2.79 if t<48.6 else .06 if t<52.1 else 2.18)
        # At the greeting, face obliquely so a front paw and its shadow separate.
        if t>54.9:target=2.07
        direction=yaw(vd) if d>.14 and not 11.9<t<12.38 else target
        az=angle(az,direction,.45 if d>.14 else .28)
        b_dir=yaw(vb) if b>.13 else (1.50 if t<7.17 else 2.66)
        bz=angle(bz,b_dir,.42)
        key(dog,'location',dp,f);key(dog,'rotation_euler',(0,0,az),f)
        key(boy,'location',bp,f);key(boy,'rotation_euler',(0,0,bz),f)
        zhop=.027*min(d,1.4)*math.sin(t*14)
        recoil=pulse(t,11.85,12.85,.27)
        wave=(pulse(t,56.43,58.21,.33)+.88*pulse(t,59.0,61.25,.33))
        key(o['Puppy · body and bow'],'location',(0,.072*recoil,.63+zhop+.027*recoil),f)
        key(o['Puppy · body and bow'],'rotation_euler',(.10*wave-.09*recoil,0,0),f)
        curious=pulse(t,20.85,23.35,.47)+pulse(t,27.35,32.14,.65)
        look_up=pulse(t,9.85,16.93,.68)+pulse(t,37.91,42.97,.68)+.8*pulse(t,52.27,57.03,.60)
        key(o['Puppy · gaze'],'rotation_euler',(-.37*look_up+.11*curious-.12*recoil,.19*curious,.16*math.sin(t*2.0)+.45*pulse(t,26.7,32,.65)),f)
        for i in (-1,1):
            key(o[f'Puppy · ear {i}'],'rotation_euler',(-.16*recoil+.085*d*math.sin(t*14+i),i*(-.82*recoil+.051*math.sin(5*t)),0),f)
            for j in (-1,1):
                leg=o[f'Puppy · leg {i} {j}'];off=Vector((i*.28,j*.35,0))
                corr=foot_offset(t,dp,DOG,(0 if i==j else .5)+(.073 if j==1 else 0),.66,off,az,.11)
                if (i,j)==(-1,-1):corr+=Vector((.04*wave,-.13*wave,.14*wave))
                key(leg,'location',legs[leg.name]+corr,f)
                key(leg,'rotation_euler',(-1.19*wave if (i,j)==(-1,-1) else 0,.18*wave if (i,j)==(-1,-1) else 0,0),f)
        key(o['Puppy · wag'],'rotation_euler',(0,0,.39*(1-recoil)*(.37+.60*smooth((t-37)/2.0))*math.sin(t*15)),f)
        for i in (-1,1):
            leg=o[f'Child leg {i}'];shoe=o[f'Child shoe {i}']
            corr=foot_offset(t,bp,BOY,0 if i<0 else .5,.70,Vector((i*.17,-.105,0)),bz,.10)
            key(shoe,'location',legs[shoe.name]+corr,f);key(leg,'location',legs[leg.name]+corr*.48,f);key(leg,'rotation_euler',(-corr.y*1.40,0,0),f)
        speak=max(pulse(t,a-.10,z+.04,.22) for a,z in CUES)
        key(o['Child · gaze'],'rotation_euler',(.20+.13*pulse(t,4.49,6.96,.45)-.24*pulse(t,10.40,13.6,.50)+.035*speak*math.sin(t*12),0,.13+.17*pulse(t,25.9,32.6,.50)),f)
        original=(.30*min(1.2,b)*math.sin(t*8.4),.17,0)
        point=pulse(t,26.6,30.7,.47)+pulse(t,44.9,47.9,.55)+pulse(t,50.3,53.43,.49)
        key(other,'rotation_euler',(original[0]-1.28*point,-.20-.34*point,0),f)
        avg=bpy.data.objects['Child smile proxy'];key(avg,'scale',(.080,.024,.027+.022*speak*(.46+.54*math.sin(t*11)**2)),f)
        offset=Quaternion((0,0,1),bz)@Vector((-.31,-.43,.94+.09*pulse(t,2.32,4.62,.61)))
        carry=bp+offset
        settle=smooth((t-4.40)/.94)
        dest=carry.lerp(at,settle)
        key(lamp,'location',dest,f)
        key(lamp,'rotation_euler',(-.63*(1-settle),0,angle(bz+math.pi,final.z,settle)),f)
        envelope=1-smooth((t-6.60)/.37)
        hand_at=dest if t<5.40 else press+Vector((-.025,0,.06*(1-pulse(t,5.98,6.62,.24))))
        hand_rot=aim_arm(boy,swing,hand_at,original_arm)
        key(swing,'rotation_euler',tuple(original[i]*(1-envelope)+hand_rot[i]*envelope for i in range(3)),f)
        dist=(hand_at-boy.location-(Quaternion((0,0,1),bz)@original_arm)).length
        stretch=min(.80,max(.47,dist*.97)) if t<6.61 else .47
        reach=(stretch-.47)*envelope
        key(hand,'location',(0,-.021,-.47-reach),f)
        key(o['Child forearm -1'],'location',(0,-.013,-.31-reach*.51),f)
        key(o['Child forearm -1'],'scale',(.084,.10,.182+reach*.50),f)
        key(button,'location',(0,.028,.105-.010*pulse(t,6.05,6.63,.23)),f)
        key(beam,'energy',0 if t<6.30 else 5200,f)
        glow.default_value=.0 if t<6.30 else .83
        glow.keyframe_insert('default_value',frame=f)
    h=o['YardEntry.GateHinge']
    for f,x in ((1,-1.57),(15,-1.57),(40,-.55)):key(h,'rotation_euler',(0,0,x),f)

def camera(s):
    verts=[
      (0,'01A · Gate',(.9,2.7,2.65),(-4.19,-1.60,.95),27),
      (3.65,'01B · Set down',(.94,-6.78,2.30),(-1.77,-3.38,1.13),37),
      (5.60,'01C · Switch',(.13,-5.64,1.52),(-1.15,-4.18,.79),55),
      (7.22,'01D · Into the beam',(8.3,-6.45,4.55),(.25,.3,1.62),28),
      (10,'02 · Giant reveal',(7.32,-4.32,3.14),(.83,.77,1.75),25),
      (17,'03 · Same comparison',(8.3,-6.45,4.55),(.25,.3,1.62),28),
      (26,'04 · Invitation',(4.16,-5.44,2.66),(-.95,-.76,1.25),33),
      (33,'05/06 · Same comparison',(8.3,-6.45,4.55),(.25,.3,1.62),28),
      (55,'07 · A giant hello',(7.64,-4.68,3.14),(.72,1.00,1.55),25),
    ]
    for t,n,p,target,lens in verts:
        d=bpy.data.cameras.new(n);d.lens=lens
        o=bpy.data.objects.new(n,d);s.collection.objects.link(o);o.location=p;set_builder.base.aim(o,target)
        s.timeline_markers.new(n,frame=round(t*FPS)+1).camera=o

def main():
    OUT.mkdir(exist_ok=True,parents=True)
    s=configure();animate(s);camera(s)
    s.frame_set(1)
    s.render.filepath='//frames/ep01_'
    for sc in bpy.data.screens:
        for ar in sc.areas:
            if ar.type=='VIEW_3D':ar.spaces.active.region_3d.view_perspective='CAMERA'
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Pipole_EP001_Animatic_V3.blend'),compress=True)
    if '--blend-only' in sys.argv[A+3:]:return
    for second in (2.5,5.83,6.5,11,23,29,40,47,53,57.5):
        s.frame_set(round(second*FPS)+1)
        s.render.filepath=str(OUT/f'still_{second:04.1f}.png');bpy.ops.render.render(write_still=True)
if __name__=='__main__': main()
