"""Build Pipole’s independent playroom and optional character staging in Blender."""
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


def build(proxies):
    global COL
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    def zone(name):
        global COL
        COL=bpy.data.collections.new(name)
        s.collection.children.link(COL)
        return COL
    def paint(o,m):
        o.data.materials.clear();o.data.materials.append(m)
    def label(name,t,p,size,m,rot=(math.pi/2,0,0)):
        cu=bpy.data.curves.new(name,'FONT');cu.body=t;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size
        o=bpy.data.objects.new(name,cu);COL.objects.link(o);o.location=p;o.rotation_euler=rot;cu.materials.append(m)
        return o
    def textured_floor():
        woods=[mat('Floor plank %02d'%i,c,.62) for i,c in enumerate(('E7AA70','E4A66A','EBB078','E4A36B','F0BA82','E9AC71','E4A771'))]
        for row in range(15):
            y=-3.42+row*.48
            cuts=[-4.54,-3.76+(row%3)*.43,-2.07+(row%3)*.43,-.38+(row%3)*.43,1.31+(row%3)*.43,3+(row%3)*.43,4.54]
            for a,b in zip(cuts,cuts[1:]):
                box('Rounded plank',((a+b)/2,y,-.036),(b-a-.006,.474,.076),R.choice(woods),.009)
    def ring(n,c,r,z,m,d=.018,ph=0,a=0,b=math.tau):
        x,y=c
        pts=[(x+r[0]*math.cos(a+(b-a)*i/72+ph),y+r[1]*math.sin(a+(b-a)*i/72+ph),z) for i in range(73)]
        return line(n,pts,d,m)
    def frame(n,x,z,w,h,m,bm):
        y=3.586
        box(n+' background',(x,y,z),(w,.063,h),bm,.050)
        for dx in (-w/2,w/2):box(n+' vertical frame',(x+dx,y-.049,z),(.066,.064,h+.08),m)
        for dz in (-h/2,h/2):box(n+' horizontal frame',(x,y-.049,z+dz),(w+.08,.064,.067),m)
    def arch(n,x,y,z,width,height,m):
        r=width/2
        outline=[(-r,0),(r,0),(r,height-r)]
        outline += [(r*math.cos(math.pi*i/25),height-r+r*math.sin(math.pi*i/25)) for i in range(1,26)]
        vs=[(x+dx,y+dy,z+dz) for dy in (-.03,.03) for dx,dz in outline]
        count=len(outline)
        fs=[tuple(range(count)),tuple(reversed(range(count,2*count)))]
        fs += [(i,(i+1)%count,(i+1)%count+count,i+count) for i in range(count)]
        me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs)
        o=geometry(n,me,(0,0,0),m)
        bev=o.modifiers.new('Soft arch edges','BEVEL'); bev.width=.018;bev.segments=3
        return o
    white=mat('Paint | vanilla cream','FFF1D5',.65); white2=mat('Paint | warm chalk','FFF9E9')
    turquoise=mat('Paint | pool blue','1CB6CA'); lagoon=mat('Paint | ocean teal','1694AB')
    sky=mat('Paint | robin egg','7AD4EB',.62); mint=mat('Fabric | soft aqua','87E1CD',.93)
    coral=mat('Paint | guava red','F45E65'); berry=mat('Fabric | raspberry','E35287')
    orange=mat('Paint | tangerine','F78437'); yellow=mat('Paint | corn yellow','FFC942')
    gold=mat('Paint | toasted honey','ECA33A'); oak=mat('Wood | maple','ECAE76')
    oakdark=mat('Wood | edge grain','C68855')
    navy=mat('Paint | midnight ink','294B69'); denim=mat('Fabric | rich blue','486ACA',.89)
    lavender=mat('Paint | lavender','9D79DB'); lime=mat('Paint | lime','8DC94B')
    leaf=mat('Paint | bright green','49BC7C'); pink=mat('Paint | soft pink','FF9EB5')
    zone('01 | Room shell, walls and window')
    textured_floor()
    box('Solid room foundation',(0,.06,-.108),(9.19,7.32,.18),oak)
    box('Back wall',(0,3.76,1.89),(9.16,.24,3.78),white,.025)
    box('Stage wall',(-4.66,.10,1.89),(.24,7.24,3.78),white,.026)
    for y,l in ((-2.25,2.66),(3.0,1.64)):
        box('East wall end',(4.66,y,1.89),(.24,l,3.78),white,.026)
    box('Wall below picture window',(4.66,.62,.50),(.24,3.11,1.0),white,.025)
    box('Wall above picture window',(4.66,.62,3.337),(.24,3.11,.894),white,.025)
    for x,p in ((-3.40,2.32),(1.827,5.47)):
        box('Entry wall return',(x,-3.68,1.89),(p,.24,3.78),white,.024)
    box('Entry wall header',(-1.54,-3.68,3.343),(1.40,.24,.875),white)
    box('Bedroom entry door',(-1.54,-3.69,1.466),(1.30,.13,2.874),turquoise,.066)
    box('Entry decorative inset',(-1.54,-3.602,1.46),(.91,.053,2.23),sky,.067)
    for x in (-2.25,-.83): box('Cream door jamb',(x,-3.53,1.48),(.15,.12,2.97),white2)
    box('Cream door lintel',(-1.54,-3.53,2.98),(1.54,.12,.14),white2)
    orb('Door knob',(-1.045,-3.505,1.30),(.088,.070,.085),gold)
    for x,y,sx,sy in ((0,3.608,9.10,.085),(-4.504,.08,.085,7.23),(4.505,.08,.085,7.23),(-3.4,-3.53,2.38,.085),(1.83,-3.53,5.43,.085)):
        box('Maple baseboard',(x,y,.113),(sx,sy,.205),oak,.021)
    for y in (-.97,.62,2.20):
        box('Window mullion',(4.518,y,1.99),(.18,.15,2.05),turquoise,.027)
    for z in (1.01,1.97,2.97):
        box('Window header and crossbar',(4.52,.62,z),(.18,3.25,.14),turquoise,.027)
    box('Wide maple window sill',(4.46,.62,.938),(.45,3.38,.16),oak,.042)
    # Physical outdoor backdrop, no image dependencies.
    outdoors=mat('Backdrop | cyan daylight','7BD4F9')
    p=outdoors.node_tree.nodes['Principled BSDF']
    p.inputs['Emission Color'].default_value=rgba('7BD4F9');p.inputs['Emission Strength'].default_value=.84
    box('Blue painted sky beyond window',(6.5,.6,2.11),(.04,7.1,4.8),outdoors)
    for x,y,z,sy,sz,m in ((6.1,-1.01,.84,1.44,.98,leaf),(6.2,2.4,.65,1.30,.89,lime)):
        orb('Distant rounded hill',(x,y,z),(.07,sy,sz),m,3)
    for y,z in ((.1,2.52),(1.92,2.88),(-1.34,2.9)):
        for j in range(4): orb('Cloud behind window',(6.17,y+j*.18,z+(.10 if j in (1,2) else 0)),(.06,.23,.16),white2)
    for side in (-1,1):
        cy=.62+side*1.63
        for j in range(7):
            y=cy+side*(j-3)*.069
            orb('Curtain sculpted fold',(4.37-(j%2)*.018,y,2.05),(.081,.089,.894+(j%2)*.05),yellow,3)
        box('Curtain ribbon',(4.274,cy,1.72),(.13,.51,.103),coral)
    rod('Curtain rod',(4.31,-1.38,2.978),(4.31,2.62,2.978),.039,.039,oak)
    zone('02 | Bedtime and storybook nook')
    arch('Blue bedroom arch',-2.73,3.585,.15,3.03,3.35,sky)
    arch('Lower bed headboard',-2.73,3.400,.30,2.34,1.34,turquoise)
    bx,by=-2.73,2.18
    box('Bed base',(bx,by,.396),(2.12,2.62,.49),turquoise,.115)
    for x in (-3.62,-1.84):
        for y in (1.16,3.20): box('Bed foot',(x,y,.167),(.22,.24,.32),lagoon,.039)
    box('Bed mattress',(bx,by,.742),(2.03,2.58,.31),white2,.136)
    for x in (-3.21,-2.28):
        box('Cloud pillow',(x,3.00,.964),(.82,.52,.237),white2,.115).rotation_euler.z=R.uniform(-.055,.055)
    box('Warm star quilt',(bx,1.785,.948),(2.043,1.73,.205),yellow,.102)
    box('Quilt folded trim',(bx,2.62,1.017),(2.063,.30,.143),orange,.064)
    box('Quilt drop over foot',(bx,.945,.765),(2.06,.17,.35),yellow,.083)
    for y in (1.17,2.40):
        line('Quilt sewn seam',[(bx- .92+i*.115,y,1.054) for i in range(17)],.011,gold)
    for i,(x,y,m) in enumerate(((-3.34,1.31,white2),(-2.62,1.59,white2),(-2.09,1.33,coral),(-3.21,2.19,coral),(-2.18,2.17,white2))):
        pts=[(x+(.115 if j%2==0 else .053)*math.cos(math.pi/2+j*math.pi/5),y+(.115 if j%2==0 else .053)*math.sin(math.pi/2+j*math.pi/5),1.054) for j in range(11)]
        line('Quilt star stitching',pts,.013,m)
    frame('Moon picture',-2.79,2.43,.79,.68,white2,denim)
    orb('Moon picture shape',(-2.88,3.513,2.46),(.153,.020,.161),yellow)
    orb('Moon crescent mask',(-2.803,3.500,2.515),(.127,.022,.125),denim)
    for q in ((-2.56,2.51),(-2.65,2.33),(-3.02,2.38)):orb('Painting star',(q[0],3.493,q[1]),(.027,.026,.029),white2)
    box('Books by the bed',(-.99,3.00,.40),(.72,.71,.73),oak,.10)
    box('Bedside door',(-.99,2.63,.434),(.60,.097,.49),coral,.074)
    orb('Round bedside handle',(-.99,2.569,.488),(.075,.027,.055),yellow)
    rod('Mushroom lamp foot',(-.99,3,.773),(-.99,3,1.116),.145,.081,lavender,24)
    orb('Mushroom lamp shade',(-.99,3,1.156),(.278,.255,.162),coral,3)
    for i in range(5):
        ang=math.tau*i/5;orb('Lamp cream spot',(-.99+.175*math.cos(ang),3+.16*math.sin(ang),1.264),(.047,.046,.018),white2)
    zone('03 | Low toy library and crafting desk')
    sx,sy=1.70,3.24
    box('Toy library colored backing',(sx,sy+.276,.837),(3.12,.085,1.57),sky,.06)
    for dx in (-1.56,-.53,.53,1.56):
        box('Cubby divider',(sx+dx,sy,.856),(.110,.635,1.62),turquoise,.039)
    for z in (.13,.71,1.31,1.65):
        box('Shelf deck',(sx,sy,z),(3.22,.66,.108),turquoise,.039)
    for i,(x,z,m) in enumerate(((.67,.31,coral),(1.71,.31,yellow),(2.75,.31,lavender),(.66,.85,leaf),(2.74,.86,coral))):
        box('Lift-out toy bin',(x,sy-.017,z),(.82,.53,.29),m,.083)
        box('Bin inset handle',(x,sy-.294,z+.019),(.21,.027,.069),navy,.028)
        if i<=2:
            r=.065; col=[yellow,white2,white2][i]
            if i==0: orb('Sorting circle',(x,sy-.291,z-.077),(r,.013,.043),col)
            elif i==1: line('Sorting triangle',[(x-r,sy-.302,z-.101),(x+r,sy-.302,z-.101),(x,sy-.302,z-.039),(x-r,sy-.302,z-.101)],.013,col)
            else:box('Sorting square',(x,sy-.30,z-.075),(.104,.029,.076),col,.016)
    bookcols=(coral,lavender,yellow,leaf,turquoise,orange)
    for i,m in enumerate(bookcols):
        x=1.37+i*.116; h=.37+(i%3)*.055
        o=box('Picture book spine',(x,sy-.03,.766+h/2),(.084,.40,h),m,.014)
        for j in range(2): box('Book spine stripe',(x,sy-.24,.83+j*.056),(.062,.018,.021),white2,.006)
    for i,m in enumerate((blue:=sky,coral,yellow,leaf)):
        box('Stacking block on shelf',(2.66+(i%2)*.18,sy-.15,1.43+(i//2)*.16),(.15,.16,.15),m,.028).rotation_euler.z=i*.08
    for i,m in enumerate((lavender,orange,leaf)):
        rod('Peg silhouette fence shape',(.67+i*.15,sy-.082,1.37),(.67+i*.15,sy-.082,1.49+i*.026),.055,.047,m,15)
    frame('Launch picture',1.20,2.60,.90,.77,oak,white2)
    frame('Rainbow picture',2.25,2.72,.83,.69,oak,sky)
    for k,m in enumerate((coral,yellow,turquoise)):
        r=.264-k*.062
        line('Rainbow print arc',[(2.25+r*math.cos(math.pi*j/24),3.51,2.62+r*math.sin(math.pi*j/24)) for j in range(25)],.024,m)
    rod('Rocket artwork body',(1.09,3.498,2.43),(1.29,3.498,2.70),.083,.066,coral,20)
    rod('Rocket orange nose',(1.29,3.498,2.70),(1.37,3.498,2.80),.066,.004,orange,20)
    orb('Rocket porthole',(1.21,3.451,2.60),(.045,.016,.045),sky)
    for x in (3.29,4.16):
        for y in (-.38,1.57): box('Craft table rounded leg',(x,y,.475),(.145,.145,.94),turquoise,.031)
    box('Maple crafting surface',(3.77,.60,.970),(1.15,2.24,.16),oak,.084)
    box('Supply drawer',(3.34,.635,.82),(.294,.91,.19),yellow,.041)
    orb('Drawer handle',(3.172,.631,.833),(.044,.104,.052),coral)
    box('Low stool seat',(2.67,.63,.443),(.57,.58,.142),coral,.082)
    for xx in (2.50,2.84):
        for yy in (.46,.80):box('Stool rounded leg',(xx,yy,.20),(.095,.095,.4),oak,.022)
    notebook=box('Open sketchbook',(3.64,.41,1.066),(.65,.68,.039),white2,.022);notebook.rotation_euler.z=-.10
    line('Sketchbook center seam',[(3.64,.09,1.091),(3.65,.72,1.091)],.009,oakdark)
    for i,m in enumerate((coral,denim,leaf,yellow)):
        a=(3.58+i*.103,.68+i*.059,1.107);b=(3.67+i*.12,.71+i*.061,1.107)
        rod('Chunky wax crayon',a,b,.024,.023,m)
    rod('Pencil cup',(4.08,.99,1.05),(4.08,.99,1.265),.131,.143,turquoise,24)
    for i,m in enumerate((coral,yellow,lavender,leaf)):
        xx=4.08+(.064 if i%2 else -.045);yy=.96+(i//2)*.082
        rod('Colored pencil',(xx,yy,1.09),(xx+.034,yy+.017,1.428+(i%2)*.048),.021,.019,m)
        rod('Pencil tapered tip',(xx+.034,yy+.017,1.428+(i%2)*.048),(xx+.043,yy+.021,1.48+(i%2)*.048),.019,.004,oak)

    zone('04 | Floor play and removable wooden railway')
    box('Round-corner play rug',(.08,-.50,.033),(4.70,3.56,.062),mint,.23)
    for side in (-1,1):
        line('Rug woven border',[(-2.08+i*.144,-.50+side*1.62,.068) for i in range(31)],.018,white2)
        line('Rug woven border',[(.08+side*2.18,-2.10+i*.146,.068) for i in range(23)],.018,white2)
        for i in range(13):
            yy=-1.79+i*.218
            line('Rug stitched dash',[(.08+side*2.12,yy,.068),(.08+side*2.04,yy,.069)],.015,turquoise if (i%3==0) else white2)
    for x,y in ((-1.75,.66),(1.94,.66),(-1.68,-1.73),(1.89,-1.72)):
        orb('Rug color dot',(x,y,.066),(.12,.12,.019),R.choice((yellow,sky,lavender,pink)))
    railcoll=zone('05 | Story props - railway modules and tracks')
    a,b=1.37,.88
    cx,cy=.03,-.46
    for i in range(40):
        t=math.tau*i/40
        pos=(cx+a*math.cos(t),cy+b*math.sin(t),.087)
        angle=math.atan2(a*math.sin(t),b*math.cos(t))
        o=box('Wooden railway sleeper',pos,(.269,.094,.055),oakdark,.015)
        o.rotation_euler.z=angle
    for plus in (-.082,.082):
        ring('Inset wooden rail',(cx,cy),(a+plus,b+plus),.122,oak,.031)
    # Locomotive uses groups so it can follow a path later.
    train=bpy.data.objects.new('Toy train locomotive root',None);COL.objects.link(train)
    before=set(COL.objects)
    box('Locomotive chassis',(0,0,.126),(.51,.35,.196),turquoise,.030)
    rod('Locomotive boiler',(-.21,0,.263),(.18,0,.263),.115,.116,coral,20)
    rod('Locomotive face',(.175,0,.263),(.215,0,.263),.115,.106,yellow,20)
    box('Driver cab',(-.185,0,.316),(.226,.301,.255),turquoise,.042)
    box('Rounded locomotive roof',(-.179,0,.458),(.283,.379,.079),denim,.039)
    rod('Engine chimney',(.107,0,.338),(.107,0,.489),.043,.048,navy,20)
    rod('Engine chimney cap',(.107,0,.472),(.107,0,.514),.063,.064,yellow,20)
    for j in (-1,1):
        box('Cab window',(-.185,j*.157,.340),(.122,.027,.114),sky,.022)
        for x in (-.187,.143):
            rod('Train large wheel',(x,j*.148,.107),(x,j*.211,.107),.101,.097,lavender,20)
            rod('Wheel round hub',(x,j*.211,.107),(x,j*.223,.107),.040,.042,white2,18)
        box('Wheel linkage',(-.020,j*.226,.105),(.345,.023,.026),yellow,.010)
    for o in set(COL.objects)-before:o.parent=train
    tt=-1.05
    train.location=(cx+a*math.cos(tt),cy+b*math.sin(tt),.13)
    train.rotation_euler.z=math.atan2(b*math.cos(tt),-a*math.sin(tt))
    for ti,m in ((-1.60,yellow),(-2.01,pink)):
        x,y=cx+a*math.cos(ti),cy+b*math.sin(ti)
        rot=math.atan2(b*math.cos(ti),-a*math.sin(ti))
        box('Colored toy wagon',(x,y,.248),(.36,.26,.18),m,.052).rotation_euler.z=rot
        for xx in (-.105,.105):
            for sign in (-1,1):
                p=Vector((x+xx*math.cos(rot)-sign*.139*math.sin(rot),y+xx*math.sin(rot)+sign*.139*math.cos(rot),.199))
                orb('Toy wagon wheel',p,(.066,.066,.066),lavender)
    for x,y,z,m in ((-1.78,-1.38,.171,pink),(-1.92,-1.35,.29,yellow),(-1.79,-1.55,.171,denim),(-1.52,-1.57,.161,orange)):
        box('Round building brick',(x,y,z),(.20,.194,.177),m,.032).rotation_euler.z=R.uniform(-.22,.22)
    stage=zone('06 | Puppet theater and make-believe')
    x,y=-3.91,-.86
    box('Theater bottom',(x,y,.399),(.62,1.86,.712),turquoise,.081)
    box('Theater lower scalloped apron',(x+.33,y,.529),(.084,1.78,.431),coral,.073)
    for offset in (-.89,.89):
        box('Theater upright',(x,y+offset,1.34),(.61,.214,2.45),coral,.062)
        box('Theater upright front stripe',(x+.33,y+offset,1.38),(.10,.064,2.38),yellow,.028)
    box('Theater story shelf',(x+.039,y,.913),(.84,1.94,.142),oak,.055)
    box('Mini theater sky backing',(x-.285,y,1.47),(.08,1.64,1.11),denim,.050)
    box('Theater crown',(x,y,2.34),(.715,2.05,.34),coral,.105)
    for i in range(9):orb('Theater curtain scallop',(x+.366,y-.81+i*.203,2.226),(.074,.125,.101),coral)
    for side in (-1,1):
        for i in range(4):
            orb('Theater curtain fold',(x+.28,y+side*(.54+i*.082),1.58),(.093,.078,.607),berry,3)
        box('Theater curtain tie',(x+.372,y+side*.65,1.415),(.062,.43,.091),yellow,.036)
    # Hand puppets as their own editable props.
    for k,(yy,m) in enumerate(((y-.23,yellow),(y+.25,lavender))):
        zz=1.30+(k%2)*.093
        orb('Hand puppet cloth body',(x+.17,yy,zz-.20),(.14,.167,.278),m,3)
        orb('Hand puppet head',(x+.188,yy,zz+.006),(.168,.177,.166),m,3)
        for side in (-1,1):
            dy=yy+side*.102
            orb('Puppet eye',(x+.327,yy+side*.063,zz+.036),(.033,.028,.030),navy)
            orb('Puppet ear',(x+.167,dy,zz+(.239 if k else .128)),(.088,.059,.163 if k else .087),m)
        orb('Puppet mouth patch',(x+.326,yy,zz-.034),(.039,.071,.044),white2)
        orb('Puppet nose',(x+.359,yy,zz-.007),(.021,.035,.024),pink)
    # Cloth bunting uses large blocks of color, drawn on one wall rather than across the room.
    coords=[(-4.49,-2.97+i*.07,2.88-.246*math.sin(math.pi*i/74)) for i in range(75)]
    line('Wall garland cord',coords,.016,oakdark)
    for i in range(10):
        yy=-2.82+i*.47; zz=2.88-.246*math.sin(math.pi*(yy+2.97)/5.18)
        verts=[(-4.484,yy-.148,zz),(-4.484,yy+.151,zz+.005),(-4.425,yy,zz-.36)]
        me=bpy.data.meshes.new('Cloth pennant');me.from_pydata(verts,[],[(0,1,2)])
        o=geometry('Single pennant',me,(0,0,0),(yellow,coral,turquoise,lavender,leaf)[i%5]); o.modifiers.new('Cloth thickness','SOLIDIFY').thickness=.019
    # Open space by the southern wall is deliberately kept clear for new props.
    zone('07 | Optional ceiling and film lighting')
    ceiling=box('Optional removable ceiling',(0,.08,3.875),(9.28,7.42,.23),white2)
    ceiling['Film use']='Toggle render and viewport visibility for camera access above the walls.'
    rod('Ceiling pendant cord',(0,-.05,3.80),(0,-.05,3.23),.024,.024,navy)
    rod('Pendant enamel shade',(0,-.05,3.12),(0,-.05,3.285),.391,.258,yellow,32)
    orb('Pendant linen diffuser',(0,-.05,3.122),(.30,.30,.019),white2)
    if proxies:
        zone('08 | Optional recurring characters - scale and blocking')
        sys.path.insert(0,str(proxies))
        from build_animatic import child,puppy
        data=set(bpy.data.objects)
        child();puppy()
        for o in set(bpy.data.objects)-data:
            o.animation_data_clear()
            for c in list(o.users_collection):c.objects.unlink(o)
            COL.objects.link(o)
        for name,c in {'Puppy · biscuit':'F7AF56','Puppy · dark ears':'B7733E','Puppy · muzzle':'FFEABD','Puppy · collar':'2BC5A9','Child · warm skin':'F3B185','Child · brown hair':'754333','Child · green shirt':'13B5C4','Child · mulberry shorts':'845CDD','Child · shoes':'F3784D'}.items():
            mat(name,c)
        boy=bpy.data.objects['Child · planted stance'];boy.location=(-1.94,-.59,.074);boy.rotation_euler.z=math.radians(83)
        dog=bpy.data.objects['Puppy · travel'];dog.location=(1.23,.71,.075);dog.rotation_euler.z=math.radians(-41)
        bpy.data.objects['Puppy · gaze'].rotation_euler=(.23,0,-.15)
        bpy.data.objects['Child · gaze'].rotation_euler=(.30,0,.18)
        bpy.data.objects['Child · arm 1'].rotation_euler=(-.43,-.09,.13)
    def area(name,p,aim,power,size,color,shape='DISK',size_y=None):
        d=bpy.data.lights.new(name,'AREA');d.shape=shape;d.energy=power;d.size=size;d.color=color
        if size_y is not None:d.size_y=size_y
        o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler()
    world=bpy.data.worlds.new('Room daylight ambient');world.use_nodes=True
    world.node_tree.nodes['Background'].inputs['Color'].default_value=(.65,.75,.91,1)
    world.node_tree.nodes['Background'].inputs['Strength'].default_value=.12
    s.world=world
    area('Window key',(4.42,.64,2.29),(-2.2,.65,.70),590,2.78,(.92,.98,1),'RECTANGLE',1.73)
    area('Warm broad ceiling bounce',(-.75,-.48,3.59),(-.1,.20,.1),310,5.3,(1,.918,.798))
    area('Soft film-side fill',(2.09,-3.25,2.73),(-1.09,.52,.69),237,4.2,(.90,.96,1))
    s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=False;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2
    s.render.resolution_x=1000;s.render.resolution_y=625
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
    try: s.view_settings.view_transform='Khronos PBR Neutral'
    except TypeError:s.view_settings.view_transform='Standard'
    s.view_settings.look='None';s.view_settings.exposure=-.51
    zone('09 | Camera setups')
    for name,p,aim,lens in (
         ('01-vista-geral',(4.20,-3.28,2.75),(-.20,.62,1.22),23.5),
         ('02-trilho',(2.41,-2.78,1.46),(.03,-.18,.72),30),
         ('03-estante-e-mesa',(-1.18,-.70,1.99),(2.02,2.21,1.18),28),
         ('04-teatrinho',(1.38,-2.86,2.00),(-3.57,-.82,1.22),28),
         ('05-contracampo',(-4.17,3.09,2.61),(.01,-.78,1.13),25),
    ):
        d=bpy.data.cameras.new(name);d.lens=lens
        o=bpy.data.objects.new(name,d);COL.objects.link(o)
        o.location=p;o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler()
    s.camera=bpy.data.objects['01-vista-geral']
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                a.spaces.active.region_3d.view_perspective='CAMERA'
                a.spaces.active.shading.color_type='MATERIAL'
    return s

def main():
    idx=sys.argv.index('--')
    options = sys.argv[idx+2:]
    proxy_paths = [value for value in options if value != '--blend-only']
    root = Path(proxy_paths[0]).resolve() if proxy_paths else None
    s=build(root)
    OUT.mkdir(parents=True,exist_ok=True)
    s.render.filepath = '//renders/playroom_'
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Pipole_Quarto_de_Brincar.blend'),compress=True)
    if '--blend-only' in options:
        return
    for o in bpy.data.collections['09 | Camera setups'].objects:
        s.camera=o; s.render.filepath=str(OUT/(o.name+'.png'));bpy.ops.render.render(write_still=True)

if __name__=='__main__': main()
