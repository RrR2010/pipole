import bpy
s=bpy.context.scene
assert s.frame_end==537 and s.render.fps==6
assert not bpy.data.libraries
o=s.objects
def sample(t):
    s.frame_set(round(t*6)+1)
    bpy.context.view_layer.update()
    hands=(o['Child hand -1'].matrix_world.translation-o['Child hand 1'].matrix_world.translation).length
    return hands, o['Puppy · travel'].location.copy(), o['Flashlight'].location.copy(), s.camera.name
a=sample(47.33);b=sample(52.66)
assert a[0]<.35 and b[0]>1.22,(a[0],b[0])
n=sample(58);f=sample(67)
assert f[1].y-n[1].y>2.6 and (f[2]-n[2]).length<1e-5
assert n[3]==f[3],(n[3],f[3])
assert (sample(79.3)[1]-sample(81.6)[1]).length<.12
s.frame_set(round(60.33*6)+1)
pos=o['Puppy · leg -1 -1'].location.z
s.frame_set(round(60.66*6)+1)
assert abs(pos-o['Puppy · leg -1 -1'].location.z)>.02
print('PASS: close/open hands, fixed lamp and matching near/far camera, dance and ambient pause.')
