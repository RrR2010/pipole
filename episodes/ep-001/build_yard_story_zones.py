"""Daylight design study with reusable staging areas for Pipole stories."""
import math
from pathlib import Path
import sys
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
import build_yard_360 as yard

def stage():
    scene = yard.build()
    box, orb, limb = yard.box, yard.orb, yard.limb
    wood=yard.solid('Play oak',(.45,.224,.087))
    end=yard.solid('Oak edges',(.24,.109,.049))
    teal=yard.solid('Paint | Lagoon',(.047,.32,.27))
    yellow=yard.solid('Paint | Marigold',(.93,.47,.064))
    coral=yard.solid('Paint | Guava',(.77,.145,.10))
    cream=yard.solid('Paint | Oat',(.84,.69,.46))
    earth=yard.solid('Bed soil',(.14,.068,.027))
    green=yard.solid('Leaf | garden green',(.165,.40,.067))
    jade=yard.solid('Leaf | cool jade',(.057,.25,.107))
    water=yard.solid('Shallow water',(.063,.33,.43))
    paintblue=yard.solid('Toy chalk blue',(.19,.48,.68))

    def peg(name, p,q,r,mat):
        return limb(name,p,q,r,r,mat)

    yard.zone('05 | Porch prop library and toys')
    sx,sy=-5.47,-7.83
    # Open front faces the yard. Children can reach both recurring bins.
    for x in (sx-.83,sx+.83):
        box('Shelf side',(x,sy,.76),(.095,.37,1.48),teal)
    box('Shelf back',(sx,sy-.178,.85),(1.74,.065,1.27),teal)
    for z in (.28,.69,1.08,1.48):
        box('Accessible shelf deck',(sx,sy,z),(1.76,.41,.084),wood)
    for i,(x,z,m) in enumerate(((-.52,.39,coral),(.04,.39,yellow),(.52,.80,cream))):
        box('Lift-out prop bin',(sx+x,sy+.035,z),(.39,.32,.14),m)
        box('Bin finger grip',(sx+x,sy+.199,z+.023),(.127,.023,.035),end,.012)
    for i in range(4):
        box('Notebook',(sx-.58+i*.077,sy+.012,.846),(.065,.20,.25-i*.012),[coral,cream,teal,yellow][i],.007)
    peg('Stacked spool',(sx+.11,sy,1.127),(sx+.11,sy,1.27),.09,yellow)
    orb('Cloth bundle',(sx+.59,sy,1.17),(.12,.13,.074),coral)

    tx,ty=-2.9,-5.51
    box('Toy chest body',(tx,ty,.265),(1.26,.69,.47),teal,.08)
    box('Toy chest dark interior',(tx,ty,.500),(1.12,.54,.06),end)
    box('Toy chest front rail',(tx,ty+.31,.502),(1.26,.10,.11),wood)
    box('Toy chest rear hinge',(tx,ty-.34,.49),(1.17,.11,.10),wood)
    lid=box('Toy chest open lid',(tx,ty-.51,.78),(1.28,.68,.11),wood,.06)
    lid.rotation_euler.x=math.radians(62)
    for x,y,z,s,m in ((-.29,.12,.58,.13,yellow),(-.04,.05,.59,.13,coral),(.21,.137,.56,.107,paintblue)):
        o=box('Loose building block',(tx+x,ty+y,z),(s,s,s),m,.02)
        o.rotation_euler.z=.5+x
    orb('Ball made of soft rubber',(tx+.91,ty+.15,.17),(.17,.17,.17),coral)
    for i in range(3):
        box('Sidewalk chalk',(tx+.52+i*.065,ty+.71,.043),(.043,.16,.041),[paintblue,yellow,cream][i],.02).rotation_euler.z=i*.22
    orb('Puppy bowl',(tx-1.0,ty+.59,.055),(.207,.19,.10),paintblue)
    orb('Water in the puppy bowl',(tx-1.0,ty+.59,.133),(.16,.143,.015),water)

    yard.zone('06 | Discovery bench')
    bx,by=6.66,-6.02
    for x in (-.81,.81):
        for y in (-.31,.31):
            box('Workbench trestle leg',(bx+x,by+y,.40),(.13,.14,.80),teal)
    box('Workbench low tray',(bx,by,.31),(1.73,.60,.075),wood)
    box('Workbench top',(bx,by,.82),(2.09,.91,.13),wood,.062)
    box('Pegboard back',(bx,by-.40,1.355),(2.06,.105,.99),teal)
    for i in range(11):
        for j in range(5):
            peg('Pegboard socket',(bx-.82+i*.164,by-.339,1.00+j*.155),(bx-.82+i*.164,by-.316,1.00+j*.155),.020,end)
    box('Experiment tray',(bx-.16,by+.185,.904),(.76,.40,.064),cream,.035)
    for x,m,z in ((-.69,paintblue,.21),(.12,yellow,.19),(.67,coral,.32)):
        peg('Clear study vessel body',(bx+x,by+.05,.889),(bx+x,by+.05,.889+z),.098,m)
        peg('Vessel lid',(bx+x,by+.05,.889+z),(bx+x,by+.05,.929+z),.102,cream)
    # Simple recognizable magnifier: open modeled ring with independent grip.
    mx,my,mz=bx+.53,by-.295,1.52
    count=24
    for i in range(count):
        a,b=math.tau*i/count,math.tau*(i+1)/count
        peg('Magnifier ring',(mx+.157*math.cos(a),my,mz+.157*math.sin(a)),(mx+.157*math.cos(b),my,mz+.157*math.sin(b)),.021,yellow)
    peg('Magnifier grip',(mx+.106,my,mz-.116),(mx+.265,my+.001,mz-.291),.032,wood)
    box('Weather notebook',(bx-.30,by+.03,.366),(.37,.27,.07),coral,.022)
    box('Low stool seat',(bx-.51,by+.92,.36),(.43,.44,.10),yellow)
    for x in (-.14,.14):
        for y in (-.13,.13):
            box('Low stool leg',(bx-.51+x,by+.92+y,.16),(.075,.075,.32),wood)

    # Move the former decorative bed away from the new working bed.
    for obj in bpy.data.collections['02 | Enclosure and garden details'].objects:
        x,y,z=obj.location
        if 6.84<x<8.45 and -3.39<y<-2.37 and z<.55:
            obj.location.x-=.86
            obj.location.y+=1.48
    yard.zone('07 | Edible garden and rain gauge')
    for j,(cx,cy) in enumerate(((8.02,-4.75),(8.54,-2.29))):
        width,length=1.38,2.14
        box('Raised bed earth',(cx,cy,.20),(width-.13,length-.15,.34),earth)
        for dx in (-1,1):
            box('Long bed plank',(cx+dx*width/2,cy,.23),(.10,length+.14,.45),wood)
        for dy in (-1,1):
            box('Short bed plank',(cx,cy+dy*length/2,.23),(width,.11,.45),wood)
        for dx in (-1,1):
            for dy in (-1,1): box('Bed corner peg',(cx+dx*(width/2-.08),cy+dy*(length/2-.08),.24),(.15,.15,.48),end)
        for i in range(6):
            x,y=cx+(.31 if i%2 else -.29),cy-.70+(i//2)*.68
            h=(.17,.35,.55)[i//2] if not j else .34
            peg('Edible garden main stem',(x,y,.33),(x,y,.37+h),.027,jade)
            for k in range(5):
                a=k*math.tau/5+(i*.49)
                leaf=orb('Crop leaves',(x+.136*math.cos(a),y+.136*math.sin(a),.40+h*.61+k*.010),(.164,.073,.042),[green,jade][k%2])
                leaf.rotation_euler.z=a
            if not j and i>3:
                for d in (-1,1):
                    orb('Ripening cherry tomato',(x+d*.144,y+.036,.39+h*.65),(.071,.070,.074),coral)
            sign=box('Crop label',(x,y-.205,.46),(.132,.033,.16),cream,.011)
            sign.rotation_euler.x=-.17
    gx,gy=6.25,-2.50
    peg('Rain-gauge stake',(gx,gy,0),(gx,gy,1.28),.045,wood)
    peg('Rain-gauge base',(gx,gy+.083,.88),(gx,gy+.083,1.29),.066,cream)
    peg('Rain-gauge visible fill',(gx,gy+.099,.911),(gx,gy+.099,1.040),.071,water)
    for i in range(5):
        box('Rain-gauge ruler marking',(gx,gy+.155,.94+i*.063),(.088,.020,.016),teal,.006)
    wx,wy=7.4,-5.95
    peg('Watering-can body',(wx,wy-.9,.035),(wx,wy-.9,.257),.164,teal)
    peg('Watering-can spout',(wx+.10,wy-.86,.16),(wx+.38,wy-.86,.365),.038,teal)
    peg('Watering-can rose',(wx+.36,wy-.86,.34),(wx+.442,wy-.86,.402),.082,cream)
    return scene

def daylight(scene):
    for o in bpy.data.collections['04 | Dusk lighting'].objects: o.hide_render=True
    for o in scene.objects:
        if o.type=='LIGHT': o.hide_render=True
    world=scene.world
    world.name='Clear morning | blue sky'
    bg=world.node_tree.nodes['Background']
    bg.inputs[0].default_value=(.36,.61,.90,1)
    bg.inputs[1].default_value=.56
    sun=bpy.data.lights.new('Morning sun','SUN')
    sun.energy,sun.angle,sun.color=3.1,math.radians(7.5),(1,.83,.65)
    o=bpy.data.objects.new(sun.name,sun); scene.collection.objects.link(o)
    o.rotation_euler=(math.radians(31),math.radians(-27),math.radians(-12))
    scene.view_settings.view_transform='AgX'
    scene.view_settings.exposure=.17

def main():
    out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
    out.mkdir(parents=True,exist_ok=True)
    scene=stage()
    daylight(scene)
    bpy.data.objects['Puppy · travel'].location=(-.42,-1.48,0)
    bpy.data.objects['Child · planted stance'].location=(-1.62,-3.80,0)
    scene.cycles.samples=44
    scene.cycles.use_denoising=False
    scene.render.resolution_x,scene.render.resolution_y=1000,625
    views=(
        ('01-manha-geral',(9.29,-5.15,6.36),(0,-1.10,1.32),25),
        ('02-varanda-e-brinquedos',(.15,-1.08,2.39),(-4.18,-6.58,.95),34),
        ('03-horta-e-ciencia',(0.44,-3.6,2.92),(7.70,-4.89,.80),36),
        ('04-planta-360',(8.80,9.68,24.10),(1.2,-2.25,.50),31),
    )
    for name,p,target,lens in views:
        d=bpy.data.cameras.new(name); d.lens=lens
        o=bpy.data.objects.new(name,d); scene.collection.objects.link(o)
        o.location=p; yard.base.aim(o,target)
    scene.camera=bpy.data.objects[views[0][0]]
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.shading.color_type='MATERIAL'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'Pipole_Quintal_Manha.blend'),compress=True)
    if '--blend-only' in sys.argv[sys.argv.index('--')+2:]:
        return
    for name,*_ in views:
        scene.camera=bpy.data.objects[name]
        scene.render.filepath=str(out/(name+'.png'))
        bpy.ops.render.render(write_still=True)

if __name__=='__main__':
    main()
