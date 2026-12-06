"""EP-001 V4 blocking. Run in Blender with the historical V3.3 scene as input."""
import bpy, math, os, sys, json
from pathlib import Path
from mathutils import Vector
S=bpy.context.scene;O=bpy.data.objects
OUT=Path(sys.argv[sys.argv.index('--')+1]).resolve();OUT.mkdir(parents=True,exist_ok=True)
fps=6
def smooth(u):u=max(0,min(1,u));return u*u*(3-2*u)
def pulse(t,a,b,e=.35):return smooth((t-a)/e)*(1-smooth((t-b)/e))
def interp(t,k):
 if t<=k[0][0]:return Vector(k[0][1:])
 for a,b in zip(k,k[1:]):
  if t<=b[0]:
   u=(t-a[0])/(b[0]-a[0]);return Vector(a[1:]).lerp(Vector(b[1:]),smooth(u))
 return Vector(k[-1][1:])
def key(o,p,v,f):setattr(o,p,v);o.keyframe_insert(p,frame=f)
def ang(a,b,u):return a+math.atan2(math.sin(b-a),math.cos(b-a))*u
def yaw(v):return math.atan2(v.x,-v.y)
# The approved set and fixed practical lamp are reused. No external meshes are required.
S.frame_set(45)
dog=O['Puppy · travel'];boy=O['Child · planted stance'];lamp=O['Flashlight'];spot=O['Flashlight.Light']
base_lamp=lamp.matrix_world.copy()
for o in list(S.objects):
 if o.animation_data:o.animation_data_clear()
 if o.type=='CAMERA':bpy.data.objects.remove(o,do_unlink=True)
for mark in list(S.timeline_markers):S.timeline_markers.remove(mark)
for d in [spot.data,bpy.data.materials['Flashlight.Warm optical glass'].node_tree]:
 if d.animation_data:d.animation_data_clear()
lamp.matrix_world=base_lamp;spot.data.energy=5250
bpy.data.materials['Flashlight.Warm optical glass'].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=.85
scene= S
S.render.engine='CYCLES';S.render.fps=fps;S.frame_start=1;S.frame_end=68*fps
S.render.resolution_x=512;S.render.resolution_y=288;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB'
S.cycles.samples=5;S.cycles.use_adaptive_sampling=False;S.cycles.use_denoising=False
S.cycles.max_bounces=1;S.cycles.diffuse_bounces=0
def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.49
 return m
core=mat('Ball · yellow marigold',(.92,.55,.034));band=mat('Ball · vermilion stripe',(.86,.085,.027))
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=.167)
ball=bpy.context.object;ball.name='Bolinha · prop';ball.data.materials.append(core);ball.data.materials.append(band)
for p in ball.data.polygons:
 p.use_smooth=True
 if abs(p.center.x-.020)<.037:p.material_index=1
upper=bpy.data.objects.new("Pipolê · upper acting pivot",None);S.collection.objects.link(upper);upper.parent=boy;upper.location=(0,0,.71)
for nm in ["Child torso","Child · gaze","Child · arm -1","Child · arm 1"]:
 q=O[nm];q.location.z-=.71;q.parent=upper
ap=O['Puppy · body and bow'];gaze=O['Puppy · gaze'];wag=O['Puppy · wag']
L=Vector((-.942,-3.786,.55)); wall=4.32; zball=.167
DK=[(0,-2.71,-.60),(1.64,-2.71,-.60),(2.92,-.70,-1.15),(3.28,-.52,-1.30),(4.03,-.53,-1.52),(6.4,-.54,-1.52),(10.4,-.54,-1.56),(12.12,-.60,-1.91),(15.1,-.58,-1.88),(27.9,-.58,-1.84),(31.0,-.48,-1.08),(34.0,-.35,.12),(37.25,-.12,1.74),(40.0,.17,2.67),(42.05,.34,2.86),(44.0,.33,2.77),(47.0,.33,2.77),(49.0,.70,1.63),(51.15,.55,.20),(54.0,-.50,-1.72),(60.8,-.50,-1.72),(62.0,-.32,-1.26),(65.7,.32,2.69),(67.95,.32,2.69)]
BK=[(0,-1.98,-2.77),(5.9,-1.98,-2.77),(7.8,-1.43,-2.29),(15,-1.52,-2.43),(41,-1.52,-2.43),(46,-1.35,-2.10),(50,-1.35,-2.10),(55,-1.62,-2.55),(59,-1.33,-2.1),(61.6,-1.33,-2.1),(67.95,-1.33,-2.10)]
BALL=[(0,.85,2.17),(.62,.84,3.33),(1.19,.82,4.02),(1.38,.82,3.97),(41.95,.82,3.97),(42.46,.70,3.44),(44.65,-.47,.08),(46.0,-1.27,-1.43),(62.15,-1.27,-1.43),(63.1,-.80,.01),(64.66,.21,2.77),(66.05,.80,4.02),(66.25,.80,3.97),(68,.80,3.97)]
def pos(q):return Vector((q.x,q.y,0))
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(name,loc,target,lens):
 d=bpy.data.cameras.new(name);d.lens=lens;o=bpy.data.objects.new(name,d);S.collection.objects.link(o);o.location=loc;aim(o,target);return o
def cut(t,c):S.timeline_markers.new(c.name,frame=round(t*fps)+1).camera=c
c0=cam('01 · A bolinha', (3.98,1.58,1.14),(.57,3.20,.51),39)
c1=cam('02 · O grandão', (6.67,-3.24,2.82),(.09,1.24,1.53),26)
c2=cam('03 · Dá licença?', (3.82,-5.89,2.48),(-.94,-.85,1.33),28)
c3=cam('04 · Uma pata, duas patas', (6.60,-2.56,2.83),(.12,1.25,1.58),25)
c4=cam('05 · Um caminho só', (8.2,-6.2,4.21),(-.06,.38,1.49),25)
c5=cam('06 · Pegou!', (4.75,.19,2.37),(.20,2.60,.67),33)
c6=cam('07 · De propósito', (7.56,-5.09,3.31),(-.33,.05,1.45),27)
c7=cam('08 · Outra vez', (8.27,-5.28,3.75),(-.09,.80,1.35),25)
c8=cam('09 · Toc', (4.57,1.90,2.10),(.41,3.39,.65),39)
for t,c in [(0,c0),(1.70,c1),(6,c2),(14.8,c3),(27.85,c4),(40.95,c5),(47,c6),(61.0,c7),(64.65,c8)]:cut(t,c)
S.camera=c0
for a in ['Dusk character fill','Porch practical pool']:
 if a in O:O[a].data.energy*=1.20
for name,p,q,w,sz,c in [('Puppy warm side',(4.1,-.7,3.2),(.0,.9,.77),170,4.3,(1,.81,.59)),('Ball wall bounce',(2.7,2.8,1.4),(.8,3.95,.16),40,1.6,(1,.90,.76))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;d.color=c;o=bpy.data.objects.new(name,d);S.collection.objects.link(o);o.location=p;aim(o,q)
def foot(t, root, dx,dy,phi,cycle,v,turn):
 q=(t/cycle+phi)%1; stance=.65
 travel=min(v*cycle,.63)
 if q<stance:offset=travel*(q-.5*stance);h=0
 else:
  u=(q-stance)/(1-stance)
  offset=travel*(.5*stance+(1-stance)*u-smooth(u));h=.135*math.sin(math.pi*u)**1.4*min(1,v*1.9)
 return Vector((dx,dy+offset,h))
speed_log=[];prev=None;total_dist=0.;a_d=1.85;a_b=2.5
for f in range(1,S.frame_end+1):
 t=(f-1)/fps
 p=pos(interp(t,DK));b=pos(interp(t,BK));bl=interp(t,BALL);b.x-=.45*(1-smooth((t-39)/5))
 vd=pos(interp(t+.07,DK))-pos(interp(t-.07,DK));vb=pos(interp(t+.08,BK))-pos(interp(t-.08,BK));speed=vd.length/.14
 if vd.length>.040 and not (3.05<t<4.45 or 9.5<t<13.5):
  target=yaw(vd)
 else:target=2.69 if t<28 else 2.84
 # On the return he looks back at the boy, then turns toward the wall to play.
 if 49<t<53.7 and vd.length<.040:target=.10
 if 53.7<t<54.65:target=ang(.10,2.69,smooth((t-53.7)/.9))
 if 42.1<t<46.8:target=2.71
 a_d=ang(a_d,target,.51)
 btarget=yaw(Vector((p.x-b.x,p.y-b.y,0))) if t<60 else 2.65
 a_b=ang(a_b,btarget,.29)
 if prev is not None:total_dist+=(bl-prev).length
 prev=bl.copy()
 key(ball,'location',(bl.x,bl.y,zball),f)
 key(ball,'rotation_euler',(-total_dist/zball,.15*math.sin(total_dist*2),.13),f)
 key(dog,'location',p,f);key(dog,'rotation_euler',(0,0,a_d),f)
 key(boy,'location',b,f);key(boy,'rotation_euler',(0,0,a_b),f)
 recoil=pulse(t,2.76,4.23,.22)+.45*pulse(t,10.25,12.6,.45)
 wave=pulse(t,17.0,22.7,.51)
 bow=pulse(t,54.7,57.45,.56)
 sniff=pulse(t,39.80,43.05,.51)
 eager=pulse(t,24.2,42.2,.75)
 callback=pulse(t,54.7,60.3,.40)
 locom=min(1.0,speed*1.65)
 bounce=.027*locom*math.cos(t*math.tau/.34)
 key(ap,'location',(0,.110*recoil,.63+bounce-.155*bow-.20*sniff),f)
 key(ap,'rotation_euler',(.08*recoil+.48*bow+.43*sniff,0,.02*math.sin(t*4)*locom),f)
 sense=pulse(t,15.3,17.2,.48)+.72*pulse(t,21.15,23.7,.53)
 looking=pulse(t,3.0,14.3,.46)+.87*pulse(t,17.6,21.20,.53)
 key(gaze,'rotation_euler',(-.30*looking+.05*sense-.12*recoil+.20*sniff,.13*sense+.10*callback,.14*sense+.055*math.sin(t*3)),f)
 for i in [-1,1]:
  key(O[f'Puppy · ear {i}'],'rotation_euler',(-.18*recoil+.10*locom*math.sin(t*13+i),i*(-.56*recoil+.20*sense+.050*math.sin(t*4)),0),f)
  for j in [-1,1]:
   f0=foot(t,p,i*.28,j*.35,(0 if i==j else .50)+(.10 if j==1 else 0),.62,speed,a_d)
   swing=wave if (i,j)==(-1,-1) else 0
   z=.52+f0.z+(.30*swing if swing else 0)
   key(O[f'Puppy · leg {i} {j}'],'location',(f0.x-.15*swing,f0.y-.19*swing,z),f)
   key(O[f'Puppy · leg {i} {j}'],'rotation_euler',(-1.05*swing,.62*swing,0),f)
 joy=.22+.40*eager+.65*callback+.35*pulse(t,65.6,68.02,.5)
 key(wag,'rotation_euler',(.36*recoil,0,joy*math.sin(t*10)*(1-.75*recoil)),f)
 ask=pulse(t,7.1,11.3,.55)
 bounce_b=pulse(t,55.15,56.45,.22); bow_b=pulse(t,57.35,60.15,.50)
 nudge=pulse(t,61.62,62.8,.42)
 speak=pulse(t,7.5,9.8,.28)+pulse(t,44.0,44.65,.18)
 key(upper,'rotation_euler',(.31*bow_b-.13*bounce_b+.53*nudge,0,.10*ask),f)
 key(O['Child · gaze'],'rotation_euler',(.16-.25*ask+.18*bow_b-.16*bounce_b+.035*math.sin(t*14)*speak,0,.17*ask+.09*bow_b),f)
 key(O['Child · arm -1'],'rotation_euler',(-1.75*ask+.38*bounce_b-.64*bow_b-.90*nudge,.17+.24*ask,0),f)
 key(O['Child · arm 1'],'rotation_euler',(-.27*ask+.48*bounce_b-.68*bow_b,-.18-.21*bounce_b,0),f)
 key(O['Child smile proxy'],'scale',(.080,.024,.028+.027*speak*(.4+.6*math.sin(12*t)**2)),f)
 for i in [-1,1]:
  cf=foot(t,b,i*.17,-.105,0 if i==-1 else .5,.78,vb.length/.16,a_b)
  key(O[f'Child shoe {i}'],'location',(cf.x,cf.y,.13+cf.z),f)
  key(O[f'Child leg {i}'],'location',(cf.x,cf.y*.50,.39+cf.z*.5),f)
# Camera coverage labels and a recoverable portable file.
for t,n in [(3.1,'BRAKE'),(18,'PAW MATCH'),(28,'FIXED LIGHT COMPARISON'),(42,'NOSE NUDGE'),(55.2,'PLAY BOW'),(66,'FINAL TOC')]:
 S.timeline_markers.new(n,frame=round(t*fps)+1)
S.frame_set(1); S.camera=c0
S.render.filepath='//frames/v4_'
note=bpy.data.texts.new('EP-001 V4 · Blocking')
note.write('O gigante e a bolinha. Working animatic at 6 FPS; set and prototype character meshes reused from V3.3. The fixed flashlight casts a practical shadow. Read the episode review for only the two dialogue lines, scene checks and scratch-media notes.\n')
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Pipole_EP001_V4_Animatic.blend'),compress=True)
if '--stills' in sys.argv:
 S.cycles.samples=12
 for t in [.9,3.4,8.5,12.3,19,29,37,42,55.7,66.5]:
  S.frame_set(round(t*fps)+1);S.render.filepath=str(OUT/f'test_{t:04.1f}.png');bpy.ops.render.render(write_still=True)
