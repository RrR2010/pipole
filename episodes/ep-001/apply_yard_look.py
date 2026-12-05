"""Pipole look-dev: clear sunny palette and readable shapes, on the existing scene."""
import math, random, re, sys
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector, Matrix
R=random.Random(28)
OUT=Path(sys.argv[sys.argv.index('--')+1]).resolve()

def rgba(hex):
    return tuple((v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4) for v in (int(hex[i:i+2],16)/255 for i in (0,2,4)))+(1,)

def mat(name, color, rough=.53):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes=True
    c=rgba(color)
    m.diffuse_color=c
    b=m.node_tree.nodes.get('Principled BSDF')
    if b is not None:
        for slot in ('Base Color','Normal'):
            for link in list(b.inputs[slot].links): m.node_tree.links.remove(link)
        b.inputs['Base Color'].default_value=c
        b.inputs['Roughness'].default_value=rough
        b.inputs['Emission Strength'].default_value=0
    return m

COL=bpy.data.collections.new('08 | Storybook color details')
bpy.context.scene.collection.children.link(COL)
def geometry(name,mesh,p,m):
    o=bpy.data.objects.new(name,mesh); COL.objects.link(o);o.location=p
    mesh.materials.append(m)
    return o

def box(name,p,d,m,b=.035):
    x,y,z=(q/2 for q in d)
    vs=[(i*x,j*y,k*z) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    fs=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs)
    o=geometry(name,me,p,m)
    if b:
        v=o.modifiers.new('Soft molded edges','BEVEL'); v.width=b;v.segments=3
        o.modifiers.new('Smooth planes','WEIGHTED_NORMAL')
    return o

ORB={}
def orb(name,p,d,m,sub=2):
    key=(m.name,sub)
    if key not in ORB:
        mesh=bpy.data.meshes.new(name); bm=bmesh.new()
        bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
        bm.to_mesh(mesh);bm.free();mesh.materials.append(m)
        for f in mesh.polygons: f.use_smooth=True
        ORB[key]=mesh
    o=bpy.data.objects.new(name,ORB[key]); COL.objects.link(o);o.location=p;o.scale=d
    return o

def rod(name,p,q,r1,r2,m,n=10):
    p,q=Vector(p),Vector(q); length=(q-p).length
    vs=[(r*math.cos(i*math.tau/n),r*math.sin(i*math.tau/n),z) for r,z in ((r1,-length/2),(r2,length/2)) for i in range(n)]
    fs=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    fs += [tuple(reversed(range(n))),tuple(range(n,n*2))]
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs)
    o=geometry(name,me,(p+q)/2,m);o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler()
    for f in me.polygons: f.use_smooth=len(f.vertices)==4
    return o

def line(name,coords,r,m):
    cr=bpy.data.curves.new(name,'CURVE');cr.dimensions='3D';cr.bevel_depth=r;cr.bevel_resolution=2
    sp=cr.splines.new('POLY');sp.points.add(len(coords)-1)
    for node,c in zip(sp.points,coords): node.co=(*c,1)
    o=bpy.data.objects.new(name,cr);COL.objects.link(o);cr.materials.append(m)
    return o

def palette():
    maps={
      'biscuit plaster':'F4CA80','warm chalk':'FFECC6','clay roof':'CE5454',
      'forest paint':'20A6BA','dark recess':'375B68','honey glass':'8ED9EF',
      'cedar':'BC7440','bark':'A06135','earth':'986243','grass':'7ABA46',
      'leaf olive':'76BD41','leaf green':'38A449','leaf light':'A7D743','leaf shade':'2A894F',
      'tangerine':'FF8F24','sandstone':'E3BD88','calendula':'FFA62B','petal cream':'FFF2C7',
      'Lawn green':'88CE49','Entry path terracotta':'F18C66','Play oak':'E89F56','Oak edges':'A96840',
      'Paint | Lagoon':'159FBC','Paint | Marigold':'FFBF24','Paint | Guava':'F65B52','Paint | Oat':'FFF0BF',
      'Bed soil':'976444','Leaf | garden green':'7DC843','Leaf | cool jade':'32A94C',
      'Shallow water':'2AADE6','Toy chalk blue':'58BDF6',
      'Puppy · biscuit':'F6AD51','Puppy · dark ears':'B66931','Puppy · muzzle':'FFF0B9',
      'Puppy · eyes and nose':'2B263A','Puppy · collar':'32C3A6','Puppy · eye glint':'FFFCEF',
      'Child · warm skin':'F3B185','Child · brown hair':'6A3D31','Child · green shirt':'05B6BD',
      'Child · mulberry shorts':'8052D9','Child · shoes':'EF7242','Child · eyes':'31283A',
      'Ball | vanilla stripe':'FFD442',
    }
    chips=['ED865B','F49363','F7A172','EC7B59','F39066','F59E74']
    for m in list(bpy.data.materials):
        n=m.name
        c=maps.get(n)
        if n.startswith('YardPatio.'):
            k=re.search(r'Clay ([1-6])$',n)
            c=chips[int(k[1])-1] if k else 'E9AD83'
        elif n.startswith('YardEntry.'):
            if 'Sage wash' in n:c=['1BBCC5','24C4C8','35C8CF'][int(n[-1])]
            elif 'braces' in n:c='1597B6'
            elif 'Sandy render' in n:c='FFE5B6'
            elif 'Clay cap' in n:c='EC8A64'
            elif 'iron' in n:c='567488'
            elif 'bronze' in n:c='FFC966'
        elif n.startswith('YardProjectionWall.'):
            c='FFF1CD' if 'Warm limewash' in n else 'F5D8A0' if 'Sanded' in n else 'E98368'
        elif 'Baked clay' in n or 'Terracotta' in n: c='F28255'
        elif 'YardPlanter' in n:
            if 'clay' in n.lower(): c='EC8153'
            elif 'soil' in n.lower(): c='925F47'
            elif 'leaf' in n.lower(): c=['4BBE58','78CC47','ACD748','2E9E60'][sum(map(ord,n))%4]
        if c: mat(n,c,.61 if ('Clay' in n or 'plaster' in n) else .49)
    lawn=bpy.data.materials['Lawn green']
    ns=lawn.node_tree.nodes; lk=lawn.node_tree.links.new
    tex=ns.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=6.4;tex.inputs['Detail'].default_value=1
    ramps=ns.new('ShaderNodeValToRGB');ramps.color_ramp.elements[0].position=.18;ramps.color_ramp.elements[0].color=rgba('78BF40')
    ramps.color_ramp.elements[1].position=.82;ramps.color_ramp.elements[1].color=rgba('A7D95A')
    lk(tex.outputs['Fac'],ramps.inputs[0]);lk(ramps.outputs[0],ns['Principled BSDF'].inputs['Base Color'])

def dressing():
    cream=mat('Accent | vanilla','FFF2CD'); pink=mat('Accent | pitaya pink','F45D91')
    coral=mat('Accent | guava red','FB6351'); yellow=mat('Accent | corn yellow','FFBF28')
    teal=mat('Accent | painted pool blue','19BDD0'); dark=mat('Accent | teal edge','228996')
    purple=mat('Accent | violet','9F78E3'); blue=mat('Accent | clear sky blue','68C8F2')
    wood=mat('Accent | honey wood','EFA45D'); seam=mat('Accent | oak grooves','CF8D53')
    dirt=mat('Accent | soil','905C39'); green=mat('Accent | lime leaf','75CD4E')
    leaf=mat('Accent | fern','33B66A'); lime=mat('Accent | leaf vein','9CDC53')
    white=mat('Accent | milk white','FFFCED')
    def flower(x,y,z,h,m):
        sx=x+R.uniform(-.055,.055);sy=y+R.uniform(-.026,.026)
        rod('Flower curved stem',(x,y,z),(sx,sy,z+h),.011,.006,leaf)
        for sig in (-1,1):
            o=orb('Flower leaf',(x+sig*.035,y,z+h*.53),(.07,.023,.017),green)
            o.rotation_euler.y=-sig*.43
        for i in range(5):
            ang=i*math.tau/5
            o=orb('Rounded petal',(sx+math.cos(ang)*.043,sy-.012,z+h+math.sin(ang)*.043),(.035,.024,.044),m)
            o.rotation_euler.y=ang
        orb('Golden button',(sx,sy-.035,z+h),(.031,.021,.031),yellow)
    # Window boxes, colored shutters and readable prop bins.
    for index,cx in enumerate((-3.68,3.47)):
        box('Window box body',(cx,-7.72,1.17),(1.42,.33,.27),teal,.048)
        box('Window box dirt',(cx,-7.72,1.303),(1.26,.25,.025),dirt,.018)
        for i in range(8):
            flower(cx-.53+i*.15,-7.715,1.31,R.uniform(.14,.33),[pink,cream,coral][(i+index)%3])
        for side in (-1,1):
            x=cx+side*1.12
            if index==0 and side==-1: continue
            box('Painted shutter',(x,-8.003,1.99),(.43,.09,1.23),teal,.023)
            for j in range(8):
                box('Shutter slat',(x,-7.952,1.51+j*.134),(.355,.049,.092),dark,.014).rotation_euler.x=.34
            for z in (1.44,2.56): box('Shutter frame rib',(x,-7.922,z),(.44,.074,.087),teal,.019)
    for i,(x,z,shape) in enumerate(((-5.99,.435,'circle'),(-5.43,.435,'triangle'),(-4.95,.845,'square'))):
        y=-7.635
        box('Bin shape badge',(x,y,z),(.128,.023,.125),cream,.019)
        if shape=='circle': orb('Circle icon',(x,y+.016,z),(.039,.012,.039),purple)
        elif shape=='square': box('Square icon',(x,y+.016,z),(.071,.023,.071),blue,.009)
        else:
            xx=x; zz=z
            line('Triangle icon',[(xx-.035,y+.019,zz-.022),(xx+.034,y+.019,zz-.022),(xx,y+.019,zz+.036),(xx-.035,y+.019,zz-.022)],.012,coral)
    # Chest hardware, molded edges and story objects visible at a child's height.
    for x in (-3.40,-2.40):
        box('Toy chest corner cap',(x,-5.145,.45),(.108,.042,.133),yellow,.018)
        orb('Toy chest screw',(x,-5.115,.447),(.020,.016,.020),cream)
    lid=bpy.data.objects['Toy chest open lid']
    lid.location.y=-5.993;lid.location.z=.844;lid.rotation_euler.x=math.radians(-64)
    for x in (-3.34,-2.48):
        rod('Toy chest lid hinge pin',(x-.055,-5.849,.531),(x+.055,-5.849,.531),.029,.029,yellow)
        box('Toy chest lid hinge strap',(x,-5.89,.583),(.104,.032,.103),yellow,.012).rotation_euler.x=-.48
    box('Toy chest front badge' ,(-2.90,-5.152,.326),(.32,.042,.19),yellow,.034)
    for i in range(5):
        orb('Dog paw badge toe' if i<4 else 'Dog paw badge pad',(-2.90+[-.061,-.022,.022,.059,0][i],-5.122,.34+[.012,.043,.041,.012,-.033][i]),(.019,.011,.025) if i<4 else (.056,.012,.037),coral)
    for cx,cy,c in [(-3.27,-5.35,pink),(-2.89,-5.30,yellow),(-2.61,-5.43,purple)]:
        box('Rounded stacking brick',(cx,cy,.564),(.185,.172,.142),c,.034)
        for dx in (-.044,.044):
            rod('Stacking brick stud',(cx+dx,cy,.632),(cx+dx,cy,.657),.032,.031,c)
    # Chalk "hop" course tucked along the edge of the patio.
    for i in range(4):
        x,y=-4.85+i*.37,-3.75
        m=[pink,blue,yellow,teal][i]
        for j in range(4):
            a=j*math.pi/2+math.pi/4; b=(j+1)*math.pi/2+math.pi/4
            r=.154
            line('Chalk hop square',[(x+r*math.cos(a),y+r*math.sin(a),.011),(x+r*math.cos(b),y+r*math.sin(b),.011)],.008,m)
        if i%2==0: rod('Chalk center dab',(x,y,.011),(x,y,.014),.017,.017,m)
    # Woodwork accents and practical fittings around the discovery bench.
    for x in (5.73,7.58):
        for z in (.84,1.70): orb('Workbench brass corner fastener',(x,-6.338,z),(.035,.021,.035),yellow)
    for i,m in enumerate((coral,purple,teal,yellow)):
        x=5.85+i*.15
        rod('Paintbrush handle',(x,-6.245,1.29),(x+.023,-6.213,1.567),.021,.017,m)
        rod('Paintbrush ferrule',(x+.022,-6.213,1.542),(x+.028,-6.197,1.603),.029,.029,cream)
        rod('Paintbrush tip',(x+.028,-6.197,1.598),(x+.039,-6.181,1.675),.028,.012,wood)
    for j in range(3):
        x=6.44+j*.12
        box('Seed envelopes',(x,-5.66,.959),(.097,.156,.033),[yellow,cream,pink][j],.013)
        orb('Seed packet seal',(x,-5.67,.98),(.028,.035,.008),[teal,pink,teal][j])
    for cy,cx in ((-4.75,8.02),(-2.29,8.54)):
        for dx in (-.69,.69):
            for yy in (cy-.97,cy+.97):
                orb('Capped bed screw',(cx+dx,yy,.461),(.034,.034,.017),cream)
        for dd in (-.54,.54):
            line('Painted wood seam',[(cx+d,cy+dd,.397) for d in (-.66,.66)],.011,seam)
    fruits=[o for o in bpy.data.objects if o.name.startswith('Ripening cherry tomato')]
    for fruit in fruits:
        q=fruit.location
        for i in range(5):
            a=i*math.tau/5
            o=orb('Tomato calyx',(q[0]+.028*math.cos(a),q[1]+.028*math.sin(a),q[2]+.061),(.035,.013,.011),leaf)
            o.rotation_euler.z=a
        rod('Tomato green stalk',(q[0],q[1],q[2]+.046),(q[0]-.017,q[1]-.03,q[2]+.112),.010,.006,leaf)
    for i in range(7):
        x,y=(6.2+R.uniform(-.24,.24),-1.24+R.uniform(-.34,.34))
        flower(x,y,.03,R.uniform(.095,.21),[pink,cream,yellow][i%3])
    # Soft color accents near the tangerine and a distinct foreground plant silhouette.
    for x,y,s in ((7.45,3.13,.88),(-5.7,2.76,.80),(8.85,-1.34,.93)):
        for j in range(8):
            a=j*math.tau/8
            q=(x+math.cos(a)*.23*s,y+math.sin(a)*.23*s,.18+(j%3)*.08)
            rod('Tapered leaf stem',(x,y,.017),q,.011,.004,leaf)
            o=orb('Pointed herb leaf',q,(.24*s,.096*s,.034*s),leaf if j%2 else green)
            o.rotation_euler=(0,-.24,a)
            line('Herb vein',[q,(q[0]+math.cos(a)*.12,q[1]+math.sin(a)*.12,q[2]+.017)],.008,lime)
    for i in range(9):
        x=7.88+R.uniform(-.54,.44); y=.50+R.uniform(-.34,.44)
        orb('Fallen tangerine leaf',(x,y,.012),(.087,.04,.013),R.choice((yellow,green,wood))).rotation_euler.z=R.random()*6

def light():
    s=bpy.context.scene
    try: s.view_settings.view_transform='Khronos PBR Neutral'
    except TypeError:s.view_settings.view_transform='Standard'
    s.view_settings.look='None'
    s.view_settings.exposure=-.12
    bg=s.world.node_tree.nodes.get('Background')
    nt=s.world.node_tree
    bg.inputs[0].default_value=(.48,.63,.85,1);bg.inputs[1].default_value=.48
    output=next(o for o in nt.nodes if o.type=='OUTPUT_WORLD')
    camera=nt.nodes.new('ShaderNodeBackground');camera.inputs[0].default_value=rgba('88D8FC');camera.inputs[1].default_value=1.55
    rays=nt.nodes.new('ShaderNodeLightPath'); mix=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(rays.outputs['Is Camera Ray'],mix.inputs[0]); nt.links.new(bg.outputs[0],mix.inputs[1]);nt.links.new(camera.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],output.inputs[0])
    sun=bpy.data.lights['Morning sun'];sun.energy=1.68;sun.color=(1,.936,.85);sun.angle=math.radians(12)
    # Sky bounce is deliberate; it keeps simple crafted forms readable in the porch shade.
    o=bpy.data.objects['Morning sun'];o.rotation_euler=(.36,-.41,-.16)
    d=bpy.data.lights.new('Broad camera-side bounce','AREA');d.energy=365;d.shape='DISK';d.size=8;d.color=(.84,.92,1)
    b=bpy.data.objects.new(d.name,d);COL.objects.link(b);b.location=(.8,-.73,6.2)
    b.rotation_euler=(Vector((.5,-4,.0))-b.location).to_track_quat('-Z','Y').to_euler()
    s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2

def main():
    s=bpy.context.scene
    s.render.resolution_x=960;s.render.resolution_y=540
    s.cycles.samples=30;s.cycles.use_denoising=False
    s.frame_set(90)
    blend_only = '--blend-only' in sys.argv[sys.argv.index('--')+2:]
    if not blend_only and not (OUT/'01-antes.png').is_file():
        s.render.filepath=str(OUT/'01-antes.png');bpy.ops.render.render(write_still=True)
    palette();dressing();light()
    def camera(name,p,target,lens):
        d=bpy.data.cameras.new(name); d.lens=lens
        o=bpy.data.objects.new(name,d);s.collection.objects.link(o)
        o.location=p;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
        return o
    toys=camera('Art | Shelf and toy chest',(-4.03,-2.90,1.96),(-4.24,-6.50,.83),25)
    garden=camera('Art | Discovery bench and garden',(2.71,-3.59,2.25),(7.70,-4.53,.84),28)
    s.frame_set(1)
    s.render.filepath = '//renders/yard_'
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Pipole_Passeio_Cores_Vivas.blend'),compress=True)
    if blend_only:
        return
    for frame,name,cam in ((90,'02-depois',None),(105,'03-brinquedos',toys),(58,'04-horta',garden),(211,'05-vista-geral',None)):
        s.frame_set(frame)
        if cam:
            marks=[(m.name,m.frame,m.camera) for m in s.timeline_markers]
            s.timeline_markers.clear()
            s.camera=cam
        s.render.filepath=str(OUT/(name+'.png'));bpy.ops.render.render(write_still=True)
        if cam:
            for title, at, original in marks:
                s.timeline_markers.new(title,frame=at).camera=original

if __name__=='__main__': main()
