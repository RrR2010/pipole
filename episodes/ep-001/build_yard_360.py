"""Pipole EP-001 extension study; run next to build_yard_study.py in Blender."""
from pathlib import Path
import math
import random
import sys
import bpy
import bmesh
from mathutils import Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_yard_study as base

R = random.Random(41)
COL = None
ORBS = {}

def solid(name, rgb, glow=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value = m.diffuse_color
    p.inputs['Emission Color'].default_value = m.diffuse_color
    p.inputs['Emission Strength'].default_value = glow
    p.inputs['Roughness'].default_value = .84
    return m

def zone(name):
    global COL
    COL = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(COL)

def link(name, mesh, p):
    o = bpy.data.objects.new(name, mesh)
    COL.objects.link(o)
    o.location = p
    return o

def mesh_shape(name, verts, faces, m):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    me.materials.append(m)
    return me

def box(name, p, d, m, b=.045):
    x,y,z = (v/2 for v in d)
    verts=[(i*x,j*y,k*z) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    o=link(name,mesh_shape(name,verts,faces,m),p)
    if b:
        bevel = o.modifiers.new('Soft edges', 'BEVEL')
        bevel.width, bevel.segments = b, 3
        o.modifiers.new('Weighted normals', 'WEIGHTED_NORMAL')
    return o

def orb(name, p, d, m):
    if m.name not in ORBS:
        mesh=bpy.data.meshes.new('Faceted globe | '+m.name)
        bm=bmesh.new()
        bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1)
        bm.to_mesh(mesh)
        bm.free()
        mesh.materials.append(m)
        for f in mesh.polygons: f.use_smooth = True
        ORBS[m.name]=mesh
    o=link(name,ORBS[m.name],p)
    o.scale=d
    return o

def limb(name, a, b, r1, r2, m):
    a,b = Vector(a), Vector(b)
    length=(b-a).length
    n=12
    verts=[(r*math.cos(i*math.tau/n),r*math.sin(i*math.tau/n),z) for r,z in ((r1,-length/2),(r2,length/2)) for i in range(n)]
    faces=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    faces.extend([tuple(reversed(range(n))),tuple(range(n,n*2))])
    mesh=mesh_shape(name,verts,faces,m)
    for f in mesh.polygons: f.use_smooth = len(f.vertices) <= 4
    o=link(name,mesh,(a+b)/2)
    o.rotation_euler = (b-a).to_track_quat('Z','Y').to_euler()
    return o

def build():
    scene = base.configure()
    materials = {}
    for name, rgb, glow in (
        ('biscuit plaster',(.63,.49,.30),.06),('warm chalk',(.76,.65,.45),.06),
        ('clay roof',(.40,.14,.072),.08),('forest paint',(.074,.24,.17),.075),
        ('dark recess',(.056,.039,.029),0),('honey glass',(.97,.41,.103),.76),
        ('cedar',(.32,.15,.068),.03),('bark',(.23,.108,.044),.03),
        ('earth',(.15,.081,.038),.025),('grass',(.13,.235,.065),.04),
        ('leaf olive',(.20,.35,.085),.05),('leaf green',(.10,.275,.088),.05),
        ('leaf light',(.30,.43,.122),.05),('leaf shade',(.052,.171,.109),.05),
        ('tangerine',(.88,.26,.032),.08),('sandstone',(.43,.34,.23),.05),
        ('calendula',(.92,.44,.055),.09),('petal cream',(.85,.71,.44),.07)
    ): materials[name]=solid(name, rgb, glow)
    P,W,T,G,D,H,C,B,E,S,L1,L2,L3,L4,F,STONE,YELLOW,CREAM=materials.values()

    zone('01 | Kitchen porch')
    box('Kitchen back wall', (1.45,-8.47,1.77),(15.72,.42,3.54),P)
    box('House volume behind porch', (1.45,-10.35,1.77),(15.67,3.46,3.54),P)
    for y,z,angle in ((-9.30,4.15,-.47),(-11.47,4.15,.47)):
        main_roof=box('Kitchen pitched roof',(1.45,y,z),(16.0,2.58,.23),T,.065)
        main_roof.rotation_euler.x=angle
    box('Roof ridge',(1.45,-10.39,4.77),(16.1,.30,.19),T,.085)
    box('Stone base', (1.45,-8.18,.20),(15.72,.16,.40),STONE)
    box('Raised porch', (1.25,-7.58,.095),(7.15,1.35,.23),STONE)
    box('Porch step', (1.25,-6.83,.037),(6.9,.46,.15),W)
    box('Doorway reveal',(.02,-8.23,1.35),(1.48,.13,2.52),D)
    for x in (-.77,.81): box('Jamb',(x,-8.10,1.37),(.15,.22,2.65),W)
    box('Lintel',(.02,-8.10,2.67),(1.73,.22,.17),W)
    for i in range(6): box('Back door board',(-.54+i*.222,-8.09,1.34),(.217,.11,2.41),G,.018)
    box('Door lower rail',(.015,-8.01,.48),(1.32,.07,.15),G)
    box('Door upper rail',(.015,-8.01,2.18),(1.32,.07,.15),G)
    orb('Brass door knob',(.48,-7.95,1.31),(.069,.052,.069),YELLOW)
    for x in (-3.68,3.47):
        box('Recessed kitchen window',(x,-8.21,1.99),(1.72,.13,1.38),D)
        for dx in (-.36,.36):
            for dz in (-.282,.282):
                box('Warm pane',(x+dx,-8.129,2.0+dz),(.66,.05,.51),H,.02)
        for dx in (-.78,0,.78): box('Window stile',(x+dx,-8.062,2),(.12,.17,1.36),G)
        for dz in (-.66,0,.66): box('Window rail',(x,-8.058,2+dz),(1.71,.16,.105),G)
        box('Deep sill',(x,-8.02,1.26),(1.9,.54,.22),W)
    for x in (-5.65,7.63): box('Porch post',(x,-6.96,1.71),(.23,.23,3.37),C)
    box('Porch header',(1.50,-6.96,3.19),(15.67,.22,.24),C)
    for i in range(47):
        x=-6.18+.334*i
        for j in range(3):
            row=box('Rounded barrel roof tile',(x,-7.13-j*.52,3.31+j*.205),(.32,.60,.14),T,.062)
            row.rotation_euler.x=-.376
    box('Woven doorstep',(.02,-7.86,.221),(1.28,.44,.045),C,.02)
    for i in range(14):
        box('Mat rib',(-.57+i*.092,-7.86,.244),(.059,.38,.017),STONE,.006)
    for xx in (-1.52,.92):
        box('Porch hook bracket',(xx,-8.12,2.77),(.105,.17,.104),C)
    box('Amber porch sconce',(.98,-8.04,2.57),(.19,.20,.23),H)
    box('Sconce cap',(.98,-8.04,2.72),(.24,.25,.08),C)
    for i in range(5):
        box('Kitchen stepping stone',(.04+(.13 if i%2 else -.12),-6.51+.38*i,-.014),(.85,.32,.10),STONE,.043).rotation_euler.z=R.uniform(-.10,.10)

    zone('02 | Enclosure and garden details')
    def fence(name, a, b):
        x1,y1=a; x2,y2=b
        dx,dy=x2-x1,y2-y1
        l=math.hypot(dx,dy)
        n=max(1,math.ceil(l/1.45))
        for i in range(n):
            f=(i+.5)/n
            x,y=x1+dx*f,y1+dy*f
            for label,z,width,height,mat in (('limewashed bay',.79,.34,1.58,P),('clay coping',1.60,.46,.14,T)):
                o=box(name+' '+label,(x,y,z),(l/n-.009,width,height),mat)
                o.rotation_euler.z=math.atan2(dy,dx)
        for x,y in (a,b):
            box(name+' pier',(x,y,.90),(.48,.49,1.80),W)
            box(name+' cap',(x,y,1.84),(.56,.56,.14),T)
    fence('West return north',(-6.55,1.99),(-6.55,4.52))
    fence('NW closure',(-6.55,4.52),(-5.72,4.52))
    fence('West return south',(-6.55,-4.18),(-6.55,-8.29))
    fence('East enclosure',(9.63,-8.26),(9.63,4.53))
    fence('North return',(6.26,4.53),(9.63,4.53))
    for i in range(7):
        x=-6.65-i*.43
        box('Outer gate stepping stone',(x,-1.1+math.sin(i*.48)*.14,-.013),(.39,.89,.055),STONE,.043)
    for j in range(36):
        x,y=7.79+R.uniform(-.67,.67),.53+R.uniform(-.48,.48)
        if ((x-7.79)/.68)**2+((y-.53)/.49)**2<1:
            orb('Leaf litter around tangerine tree',(x,y,-.019),(R.uniform(.047,.096),.05,.025),R.choice((E,C,T,S)))
    for side in (-1,1):
        box('Bench leg',(7.11+side*.61,1.95,.29),(.15,.48,.58),G)
        box('Back support',(7.11+side*.61,2.19,.66),(.12,.13,.70),G)
    for i in range(3): box('Bench seat slat',(7.11,1.76+.18*i,.56),(1.67,.157,.10),C)
    for i in range(2): box('Bench back slat',(7.11,2.17,.79+.17*i),(1.67,.10,.14),C)
    for center in ((7.65,-2.88),(-5.57,-5.45),(6.78,3.8)):
        x,y=center
        box('Small planting border',(x,y,-.01),(1.44,.92,.20),STONE,.085)
        box('Dark soil',(x,y,.08),(1.29,.78,.11),E,.058)
        for i in range(8):
            xx,yy=x+R.uniform(-.53,.53),y+R.uniform(-.29,.29)
            for j in range(3):
                o=orb('Perennial leaf',(xx+.07*(j-1),yy,.175),(.055,.04,.106),R.choice((L1,L2,L3)))
                o.rotation_euler.y=.65*(j-1)
            if i%2==0:
                z=R.uniform(.28,.45)
                limb('Calendula stem',(xx,yy,.15),(xx,yy,z),.012,.008,L2)
                for j in range(6):
                    a=math.tau*j/6
                    orb('Flower petal',(xx+.044*math.cos(a),yy+.044*math.sin(a),z),(.035,.03,.017),R.choice((YELLOW,CREAM)))
                orb('Flower eye',(xx,yy,z+.012),(.033,.033,.02),T)

    zone('03 | Tangerine tree and horizon')
    def tree(x,y,s,color,fruit=False):
        def p(a,b,c): return (x+a*s,y+b*s,c*s)
        limb('Tapered trunk',p(0,0,-.02),p(-.14,.10,2.29),.29*s,.135*s,B)
        for dx,dy,z in ((-.83,.08,2.96),(.73,-.20,2.98),(.16,.59,3.30),(-.07,-.39,3.36)):
            limb('Branch fork',p(-.07,.06,1.55),p(dx,dy,z),.115*s,.045*s,B)
        for i,(dx,dy,z,rx,ry,rz) in enumerate(((-.91,.11,2.86,.97,.76,.76),(.71,-.20,2.87,1.06,.81,.86),(.10,.60,3.47,1.03,.88,.87),(-.26,-.54,3.53,.97,.82,.69),(-.89,.59,3.53,.79,.69,.72),(.53,-.40,3.68,.68,.70,.71),(.02,-.09,4.03,.83,.77,.61),(.85,.49,3.31,.79,.72,.70))):
            o=orb('Organic canopy cluster',p(dx,dy,z),(rx*s,ry*s,rz*s),color[i%len(color)])
            o.rotation_euler=(R.uniform(-.2,.2), R.uniform(-.25,.25), R.uniform(-.5,.5))
        if fruit:
            for i,(dx,dy,z) in enumerate(((-.8,-.66,2.74),(.56,-.98,2.82),(-.46,-.94,3.18),(.40,.97,2.91),(1.11,.32,2.74),(.98,-.42,3.14),(-1.06,.34,2.67),(-.12,-.40,2.63))):
                a=p(dx,dy,z)
                orb('Tangerine',a,(.116*s,.109*s,.103*s),F)
                limb('Fruit stem',a,p(dx+.015,dy,z+.16),.012*s,.008*s,B)
                leaf=orb('Fruit leaf',p(dx+.087,dy,z+.102),(.10*s,.042*s,.022*s),L3)
                leaf.rotation_euler.y=.29
    tree(7.88,.50,1.08,(L2,L1,L3,L4,L1),True)
    for x,y,s in ((-8.0,4.3,.95),(-3.5,6.8,1.07),(2.9,7.4,1.09),(7.8,6.2,1.14),(10.9,2.0,.97),(11.27,-3.45,1.08),(-8.8,-5.55,1.09),(-9,-2.96,.85),(-8.66,1.7,.91)):
        tree(x,y,s,(L4,L2,L4,L1))
    for i in range(80):
        x,y=R.uniform(-6.4,9.55),R.uniform(-8.15,4.25)
        if (-5.55<x<5.55 and -4.69<y<4.4) or abs(y+1.1)<.66 and x<-5.5 or abs(x)<.63 and y<-4.65:
            continue
        for j in range(3):
            o=orb('Grass tuft',(x+.042*(j-1),y,.06),(.031,.039,R.uniform(.065,.13)),R.choice((S,L1,L2)))
            o.rotation_euler.y=(j-1)*.45

    zone('04 | Dusk lighting')
    def area(name,p,target,power,size,color):
        d=bpy.data.lights.new(name,'AREA')
        d.energy,d.shape,d.size,d.color=power,'DISK',size,color
        o=bpy.data.objects.new(name,d)
        COL.objects.link(o)
        o.location=p
        base.aim(o,target)
    # Diffuse fill; keep the valuable flashlight-to-wall path open.
    area('Cool open sky', (1,0,10),(1,0,0),385,11,(.52,.66,1))
    area('Porch practical pool',(.45,-7.12,3.07),(0,-5,.1),77,3.1,(1,.58,.28))
    area('Cool garden rim',(9.44,.45,5.7),(7,.50,1),110,4.8,(.52,.71,1))
    return scene

def main():
    out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
    out.mkdir(parents=True,exist_ok=True)
    scene=build()
    scene.cycles.samples=46
    scene.cycles.use_denoising=False
    scene.render.resolution_x,scene.render.resolution_y=800,450
    dog=bpy.data.objects['Puppy · travel']
    dog.location=base.NEAR
    hinge=next(o for o in scene.objects if o.name.endswith('.GateHinge'))
    assert abs(hinge.location.z)<1e-5
    assert bpy.data.objects.get('YardProjectionWall.ProjectionCenter') is not None
    views=(
      ('01-shadow-near',(8.3,-6.45,4.55),(.25,.3,1.62),28),
      ('02-shadow-far',(8.3,-6.45,4.55),(.25,.3,1.62),28),
      ('03-porch',(3.2,3.85,2.45),(1.3,-6.6,1.24),23),
      ('04-gate',(3.6,1.60,1.40),(-5.3,-1.16,1.32),23),
      ('05-tangerine',(0.1,-3.9,1.33),(7.00,.40,2.00),28),
      ('06-overhead',(10.2,-10.1,22.0),(1,-1.45,.5),32),
      ('07-puppy-height',(-3.5,-3.8,.64),(5.8,1.8,1.14),24),
    )
    for name,p,target,lens in views:
        data=bpy.data.cameras.new(name)
        data.lens=lens
        cam=bpy.data.objects.new(name,data)
        scene.collection.objects.link(cam)
        cam.location=p
        base.aim(cam,target)
    scene.camera=bpy.data.objects[views[0][0]]
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.shading.color_type='MATERIAL'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'Pipole_Quintal_360.blend'),compress=True)
    for name,*_ in views:
        dog.location=base.FAR if name=='02-shadow-far' else base.NEAR
        hinge.rotation_euler.z=math.radians(-66) if name=='04-gate' else 0
        scene.camera=bpy.data.objects[name]
        scene.render.filepath=str(out/(name+'.png'))
        bpy.ops.render.render(write_still=True)

if __name__=='__main__':
    main()
