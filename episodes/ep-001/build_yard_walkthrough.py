"""Pipole morning walkthrough: motion, camera blocking and editable animation."""
from pathlib import Path
import math
import sys
import bpy
from mathutils import Vector, Quaternion
from bpy_extras.object_utils import world_to_camera_view

FPS=12
SECONDS=18.0
N=int(SECONDS*FPS)
OUT=Path(sys.argv[sys.argv.index('--')+1]).resolve()

def smooth(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)

def mix(t,a,b,d=1.0):
    return smooth((t-a)/d)*smooth((b-t)/d)

def path(t,points):
    if t<=points[0][0]: return Vector(points[0][1])
    for i in range(1,len(points)):
        b,p=points[i]; a,q=points[i-1]
        if t<=b:
            # Eased starts and stops; constant pace across most of each segment.
            x=(t-a)/(b-a)
            e=.18
            if x<e: k=x*x/(2*e*(1-e))
            elif x>1-e: k=1-(1-x)**2/(2*e*(1-e))
            else: k=(x-e/2)/(1-e)
            return Vector(q).lerp(Vector(p),k)
    return Vector(points[-1][1])

DOG=[(0,(-5.95,-1.12,0)),(1.09,(-4.62,-1.11,0)),(2.35,(-3.40,-3.02,0)),(3.64,(-2.04,-4.83,0)),(5.18,(-2.02,-4.83,0)),(5.90,(-1.60,-5.02,0)),(7.63,(.58,-4.91,0)),(9.04,(2.54,-4.68,0)),(10.57,(4.48,-4.29,0)),(11.50,(5.76,-3.82,0)),(12.22,(6.07,-3.21,0)),(12.75,(6.1,-3.18,0))]
BOY=[(0,(-6.05,-.88,0)),(1.52,(-4.74,-.95,0)),(2.61,(-4.05,-2.84,0)),(3.76,(-3.22,-4.45,0)),(5.53,(-3.22,-4.45,0)),(6.48,(-2.28,-3.57,0)),(8.66,(.98,-3.34,0)),(10.61,(3.71,-3.73,0)),(12.23,(5.13,-3.02,0)),(13.46,(5.61,-2.47,0)),(15.26,(5.61,-2.47,0)),(16.57,(6.75,-1.12,0)),(17.33,(7.17,-.50,0))]
BALL=[(0,(-1.99,-5.36,.17)),(5.63,(-1.99,-5.36,.17)),(5.91,(-1.52,-5.35,.17)),(7.75,(1.52,-5.20,.17)),(9.17,(3.79,-4.93,.17)),(10.63,(5.35,-4.49,.17)),(11.45,(5.80,-4.20,.17)),(12.29,(5.91,-4.14,.17))]
def heading(p,t,points,default):
    v=path(t+.14,points)-path(t-.14,points)
    if v.length>.028: return math.atan2(v.x,-v.y)
    return default

def angmix(a,b,k):
    return a+math.atan2(math.sin(b-a),math.cos(b-a))*k

def key(o,prop,val,f):
    setattr(o,prop,val)
    o.keyframe_insert(data_path=prop,frame=f,group="Walkthrough")

def pose_character(s):
    ob=bpy.data.objects
    dog=ob['Puppy · travel']; boy=ob['Child · planted stance']
    dh=ob['Puppy · gaze']; bh=ob['Child · gaze']; body=ob['Puppy · body and bow']
    blegs=[]; dlegs=[]
    for i in (-1,1):
        blegs.append((i,ob[f'Child leg {i}'],ob[f'Child shoe {i}']))
        for j in (-1,1): dlegs.append((i,j,ob[f'Puppy · leg {i} {j}']))
    source={o.name:o.location.copy() for o in [*[l for _,l,_ in blegs],*[p for _,_,p in blegs],*[l for _,_,l in dlegs]]}
    ball=ob['Ball made of soft rubber']
    r=.17
    stripe=bpy.data.materials.new('Ball | vanilla stripe');stripe.diffuse_color=(.83,.68,.34,1);stripe.use_nodes=True
    stripe.node_tree.nodes.get("Principled BSDF").inputs['Base Color'].default_value=stripe.diffuse_color
    ball.data.materials.append(stripe)
    for poly in ball.data.polygons:
        if abs(poly.center.z)<.20: poly.material_index=1
    ori=Quaternion((1,0,0,0)); prev=path(0,BALL)
    ball.rotation_mode='QUATERNION'
    az,bz=1.0,1.1
    em=Vector((6.88,-2.32,.4))
    def actor_heading(t,points,bias):
        v=path(t+.1,points)-path(t-.1,points)
        if v.length>.022: return math.atan2(v.x,-v.y)
        return bias
    def gait(t,pts,rot,offset,phase,period,amp,root):
        # During stance the foot stays at a fixed world position.
        k=math.floor(t/period+phase)
        u=t/period+phase-k
        anchor=(k-phase)*period
        a,b=path(anchor+.18*period,pts),path(anchor+1.18*period,pts)
        speed=(b-a).length/period
        y0=actor_heading(anchor+.18*period,pts,rot)
        y1=actor_heading(anchor+1.18*period,pts,rot)
        def foot(p,y):
            return p+Quaternion((0,0,1),y)@offset
        blend=smooth((u-.62)/.38)
        v=foot(a,y0).lerp(foot(b,y1),blend)
        lift=amp*min(1,speed/1.18)*math.sin(math.pi*max(0,(u-.62)/.38))
        if speed<.08: return Vector((0,0,0))
        corr=Quaternion((0,0,1),-rot)@(v-root)-offset
        corr.z=lift
        if corr.length>.42: corr=corr.normalized()*.42
        return corr
    for f in range(1,N+1):
        t=(f-1)/FPS
        dp,bp=path(t,DOG),path(t,BOY)
        dog_speed=(path(t+.08,DOG)-path(t-.08,DOG)).length/.16
        boy_speed=(path(t+.08,BOY)-path(t-.08,BOY)).length/.16
        da=heading(dp,t,DOG,az)
        ba=heading(bp,t,BOY,bz)
        if 3.9<t<5.73:
            da=angmix(da,0.03,mix(t,3.9,6.16,.35))
            ba=angmix(ba,1.65,mix(t,3.9,6.07,.45))
        if t>12.36:
            look=em-dp
            da=angmix(da,math.atan2(look.x,-look.y),smooth((t-12.36)/.84))
        if 13.47<t<15.32:
            look=em-bp
            ba=angmix(ba,math.atan2(look.x,-look.y),smooth((t-13.47)/.62))
        az,bz=angmix(az,da,.39),angmix(bz,ba,.34)
        key(dog,'location',dp,f)
        hop=.022*min(1,boy_speed)*math.sin(math.tau*t/.51)
        key(boy,'location',bp+Vector((0,0,hop)),f)
        key(dog,'rotation_euler',(0,0,az),f);key(boy,'rotation_euler',(0,0,bz),f)
        sniff=mix(t,4.35,5.98,.32)*.53 + mix(t,12.42,15.3,.48)*.48
        sniff+=mix(t,12.72,14.7,.23)*.049*math.sin(t*23)
        key(body,'location',(0,-.037*sniff,.63-.105*sniff+.024*min(dog_speed,1)*math.sin(t*18)),f)
        key(body,'rotation_euler',(.085*sniff,0,.012*math.sin(t*9)),f)
        key(dh,'rotation_euler',(sniff+.04*math.sin(t*6),.052*math.sin(t*3),.10*math.sin(t*2)+.18*mix(t,15.1,17.7,.5)),f)
        key(bh,'rotation_euler',(.11+.15*mix(t,3.75,5.8,.52)+.19*mix(t,12.9,15.54,.48),0,.09*math.sin(2.3*t)),f)
        key(ob['Puppy · wag'],'rotation_euler',(0,.04*math.cos(t*8),(.44+.19*mix(t,5.45,12,.40))*math.sin(t*17)),f)
        for j in (-1,1):
            key(ob[f'Puppy · ear {j}'],'rotation_euler',(.08*min(dog_speed,1.5)*math.sin(t*16+j)-.04*sniff,j*.10*math.sin(t*13),0),f)
            reach=mix(t,13.5,15.21,.35) if j==-1 else 0.0
            swing=j*.31*min(boy_speed,1.4)*math.sin(t*math.tau/.73)
            key(ob[f'Child · arm {j}'],'rotation_euler',(-1.49*reach+swing,j*(.20+reach*.18),j*reach*.16),f)
        for i,leg,shoe in blegs:
            corr=gait(t,BOY,bz,Vector((i*.17,-.105,0)),0 if i==1 else .5,.73,.145,bp)
            key(shoe,'location',source[shoe.name]+corr-Vector((0,0,hop)),f)
            key(leg,'location',source[leg.name]+corr*.47,f)
            key(leg,'rotation_euler',(-corr.y*1.39,0,0),f)
        for i,j,o in dlegs:
            off=Vector((i*.28,j*.35,0))
            phase=0 if i==j else .5
            phase+=.08 if j==1 else 0
            corr=gait(t,DOG,az,off,phase,.54,.135,dp)
            key(o,'location',source[o.name]+corr,f)
        pos=path(t,BALL); delta=pos-prev
        if delta.length>1e-6: ori=Quaternion(Vector((0,0,1)).cross(delta).normalized(),delta.length/r)@ori
        key(ball,'location',pos,f);key(ball,'rotation_quaternion',ori,f);prev=pos

def cameras(s):
    cuts=[
      (0,3.35,'A · Through the gate',(1.25,1.2,2.06),(.92,.4,1.72),(-5.22,-1.4,.91),(-3.87,-2.87,1.03),28),
      (3.35,6.0,'B · A ball by the toy chest',(-.43,-6.65,1.35),(-.25,-6.42,1.29),(-2.70,-5.05,.92),(-2.47,-5.00,.76),25),
      (6.0,10.89,'C · Across the patio',(-1.73,.80,2.36),(4.21,.76,2.46),(-1.29,-4.45,.89),(4.85,-4.04,.87),27),
      (10.89,15.5,'D · At the garden',(3.71,-5.65,2.03),(4.53,-5.41,2.14),(6.43,-3.80,.88),(6.90,-3.23,.96),25),
      (15.5,18.0,'E · The yard from above',(4.55,1.88,4.73),(8.67,8.79,20.27),(6.42,-1.42,.75),(1.19,-2.20,.60),29),
    ]
    for a,b,name,c0,c1,p0,p1,lens in cuts:
        d=bpy.data.cameras.new(name);d.lens=lens
        o=bpy.data.objects.new(name,d);s.collection.objects.link(o)
        f0=round(a*FPS)+1;f1=min(N,round(b*FPS))
        mark=s.timeline_markers.new(name,frame=f0);mark.camera=o
        for f in range(f0,f1+1):
            u=(f-f0)/max(1,f1-f0)
            ease=smooth(u)
            k=.72*u+.28*ease
            p=Vector(c0).lerp(Vector(c1),k); target=Vector(p0).lerp(Vector(p1),k)
            key(o,'location',p,f)
            key(o,'rotation_euler',(target-p).to_track_quat('-Z','Y').to_euler(),f)
            if name.startswith('E'): key(d,'lens',lens-2.7*k,f)

def main():
    s=bpy.context.scene
    s.render.engine='CYCLES'
    s.cycles.samples=5
    s.cycles.use_adaptive_sampling=False
    s.cycles.use_denoising=False
    s.cycles.max_bounces=1
    s.cycles.diffuse_bounces=0
    # Stable, cheap materials for the preview: remove procedural microtexture from terracotta.
    for m in bpy.data.materials:
        if m.name.startswith('YardPatio.') and m.use_nodes:
            bs=m.node_tree.nodes.get('Principled BSDF')
            for sock in ('Base Color','Normal'):
                for link in list(bs.inputs[sock].links): m.node_tree.links.remove(link)
            bs.inputs['Base Color'].default_value=m.diffuse_color
    s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.75
    s.view_settings.exposure=.28
    s.render.fps=FPS
    s.frame_start,s.frame_end=1,N
    s.render.resolution_x,s.render.resolution_y=640,360
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB'
    hinge=bpy.data.objects['YardEntry.GateHinge']
    for f,z in ((1,-1.56),(23,-1.56),(37,-.70),(45,-.70)):
        key(hinge,'rotation_euler',(0,0,z),f)
    pose_character(s); cameras(s)
    s.frame_set(1)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
    s.render.filepath=str(OUT/'frames'/'walk_')
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Pipole_Passeio_Quintal.blend'),compress=True)
    if '--blend-only' in sys.argv[sys.argv.index('--')+2:]:
        return
    # Check a contact-sheet sample before the complete render.
    for f in (10,48,67,90,144,171,193,215):
        s.frame_set(f)
        p=world_to_camera_view(s,s.camera,bpy.data.objects['Puppy · travel'].location+Vector((0,0,.65)))
        print(f"SHOT {f}: {s.camera.name} | dog screen {p.x:.2f}, {p.y:.2f} | depth {p.z:.2f}",flush=True)
        s.render.filepath=str(OUT/f'check_{f:03d}.png')
        bpy.ops.render.render(write_still=True)

if __name__=='__main__': main()
