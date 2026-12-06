"""Smoke-check the V4 storyboard as staged in its editable Blender scene."""
import bpy, math
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
S=bpy.context.scene;O=bpy.data.objects
dog=O['Puppy · travel'];ball=O['Bolinha · prop'];light=O['Flashlight.Light']
def frame(t):S.frame_set(round(t*S.render.fps)+1)
def project(p,origin):
 s=(4.32-origin.y)/(p.y-origin.y)
 return origin+(p-origin)*s
def ndc(o):return world_to_camera_view(S,S.camera,o.matrix_world.translation)
def check_visible(o):
 p=ndc(o); assert .02<p.x<.98 and .025<p.y<.98 and p.z>0, (o.name,S.camera.name,list(p))
assert abs(S.frame_end/S.render.fps-68)<1.e-9
coords=[]
for t in [0,.9,1.33,3.33,8.5,12.33,19,29,37,40,42,55.67,63.5,66.5]:
 frame(t);coords.append(light.matrix_world.translation.copy());assert abs(light.data.energy-5250)<.1
assert max((p-coords[0]).length for p in coords)<1e-6
frame(.08); first=ball.matrix_world.translation.copy()
frame(1.5); stopped=ball.matrix_world.translation.copy()
assert stopped.y-first.y>1.5
frame(2.6);assert (ball.matrix_world.translation-stopped).length<.002
frame(3.33); check_visible(ball);check_visible(dog)
frame(16); paw0=O['Paw -1 -1'].matrix_world.translation.copy()
frame(19); paw=O['Paw -1 -1']; check_visible(paw)
shadow=project(paw.matrix_world.translation,coords[0])
assert paw.matrix_world.translation.z-paw0.z>.40 and shadow.z>.55, (paw0,paw.matrix_world.translation,shadow)
ss=world_to_camera_view(S,S.camera,shadow);assert .07<ss.x<.98 and .06<ss.y<.98,list(ss)
frame(29); check_visible(light);check_visible(ball);check_visible(dog); c=S.camera
near=(4.32-coords[0].y)/(dog.matrix_world.translation.y-coords[0].y)
frame(40);assert S.camera==c;check_visible(ball);check_visible(dog)
far=(4.32-coords[0].y)/(dog.matrix_world.translation.y-coords[0].y)
assert near>3.5 and far<1.4
frame(42);check_visible(ball); nose=(O['Nose'].matrix_world.translation-ball.matrix_world.translation).length;assert .135<nose<.205,nose
frame(45);assert ball.matrix_world.translation.y<.15
frame(66.5);check_visible(ball);assert (ball.matrix_world.translation-stopped).length<.035
print(f'PASS 68 s, fixed lamp, paw projected at z={shadow.z:.2f} m, uncut approach {near:.2f}× → {far:.2f}×, nose center {nose:.3f} m from ball center and return to wall')
