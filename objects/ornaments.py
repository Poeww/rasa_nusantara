"""Low-poly site ornaments that complement the existing park layout."""
import numpy as np
from config import COLORS as C
from core.scene import Node
from core.primitives import box, cylinder, sphere, roof, custom_mesh


def _umbrella(position, colors=("#C84C4C", "#F5E7D1"), radius=1.5):
    item = Node("Striped Parasol", position=position)
    item.add(cylinder(.07, 2.0, C["dark_wood"], position=(0, 0, 0)))
    for i in range(8):
        a0, a1 = i * np.pi / 4, (i + 1) * np.pi / 4
        verts = [[0,0,2.05], [radius*np.cos(a0),radius*np.sin(a0),2.05],
                 [radius*np.cos((a0+a1)/2),radius*np.sin((a0+a1)/2),1.55],
                 [radius*np.cos(a1),radius*np.sin(a1),2.05]]
        item.add(custom_mesh(verts, [[0,1,2,3]], colors[i % 2], name="Parasol Panel"))
    return item


def create_dining_set(position):
    set_ = Node("Outdoor Dining Set", position=position)
    set_.add(cylinder(.8, .14, C["wood"], position=(0, 0, .85)),
             cylinder(.12, .82, C["dark_wood"], position=(0, 0, .03)),
             cylinder(.42, .12, C["dark_wood"]))
    for a in range(4):
        ang = a*np.pi/2
        x,y=1.35*np.cos(ang),1.35*np.sin(ang)
        chair=Node("Cafe Chair",position=(x,y,0),rotation=(0,0,-a*90))
        chair.add(box(.62,.62,.12,C["wood"],position=(0,0,.45)),
                  box(.62,.12,.6,C["dark_wood"],position=(0,.25,.55)))
        for dx in (-.23,.23):
            for dy in (-.23,.23): chair.add(box(.08,.08,.45,C["dark_wood"],position=(dx,dy,0)))
        set_.add(chair)
    set_.add(_umbrella((0,0,.95)))
    return set_


def _flower_planter(position,rotation=0):
    bed=Node("Flower Bed",position=position,rotation=(0,0,rotation))
    bed.add(box(3,1,.2,C["stone"]),box(2.8,.8,.1,C["soil"],position=(0,0,.2)))
    colors=("#F2A6B3","#F4C542","#F4F0E8","#E76F51")
    for i,x in enumerate(np.linspace(-1.1,1.1,5)):
        for y in (-.22,.22):
            bed.add(sphere(.14,C["leaf"],segments=8,rings=5,position=(x,y,.37)),
                    sphere(.12,colors[(i+int(y>0))%4],segments=8,rings=5,position=(x,y,.48)))
    return bed


def create_plaza():
    plaza=Node("Nusantara Plaza",position=(0,-8.5,0))
    plaza.add(cylinder(3.0,.12,"#A8A59D",segments=32),
             cylinder(2.72,.06,"#E8D8BB",segments=32,position=(0,0,.12)),
             cylinder(1.8,.04,"#A65D40",segments=32,position=(0,0,.18)))
    # Eight-point star, with alternating terracotta and cream rays.
    verts=[]
    for i in range(16):
        a=np.pi*i/8
        r=1.58 if i%2==0 else .62
        verts.append([r*np.cos(a),r*np.sin(a),.23])
    for i in range(8):
        plaza.add(custom_mesh([[0,0,.24],verts[2*i],verts[(2*i+1)%16],verts[(2*i+2)%16]],
                             [[0,1,2,3]],("#E8D8BB" if i%2==0 else "#A65D40"),name="Eight Point Star"))
    return plaza


def create_flags():
    flags=Node("Nusantara Flags")
    for i,color in enumerate(("#C8443D","#E2B83E","#3977A8")):
        x=-4+i*1.5
        flags.add(cylinder(.055,3.5,C["dark_wood"],position=(x,8.5,0)))
        flags.add(box(.95,.07,1.7,color,position=(x+.48,8.45,2.35)))
        flags.add(box(.95,.08,.18,"#E8D8BB",position=(x+.48,8.40,2.35)))
    return flags


def create_trash_bin(position,color,name):
    b=Node(name,position=position)
    b.add(box(.65,.65,.9,color),box(.75,.75,.13,C["dark_wood"],position=(0,0,.9)),
          box(.25,.04,.06,C["black"],position=(0,-.34,.65)))
    return b


def create_signpost():
    sign=Node("Direction Signpost",position=(4,-18,0))
    sign.add(cylinder(.1,2.8,C["dark_wood"]),
             box(2.3,.18,.45,C["wood"],position=(.65,-.05,2.35)),
             box(2.0,.12,.36,C["cream"],position=(.65,-.16,2.4)))
    for z in (1.6,2.05):
        sign.add(box(1.8,.14,.28,C["wood"],position=(.55,.02,z)))
    return sign


def create_tropical_pot(position):
    plant = Node("Tropical Planter", position=position)
    plant.add(cylinder(.42,.48,C["roof"],segments=10),
              cylinder(.35,.06,C["soil"],segments=10,position=(0,0,.48)))
    for index,angle in enumerate((0,60,120,180,240,300)):
        rad=np.radians(angle)
        leaf=Node("Long Tropical Leaf",position=(.16*np.cos(rad),.16*np.sin(rad),.52),
                  rotation=(0,25,angle))
        leaf.add(box(.12,.72,.07,C["leaf"] if index%2 else C["light_leaf"],
                     position=(0,0,.1)))
        plant.add(leaf)
    return plant


def create_pergola():
    garden=Node("Pool Karaoke Pergola",position=(2,13,0))
    for x in (-2,2):
        for y in (-2.5,2.5):
            garden.add(box(.22,.22,2.8,C["dark_wood"],position=(x,y,0)))
    for y in (-2.5,2.5):
        garden.add(box(4.4,.24,.2,C["wood"],position=(0,y,2.8)))
    for x in (-2,-1,0,1,2):
        garden.add(box(.18,5.2,.15,C["wood"],position=(x,0,2.9)))
    garden.add(box(3.2,.75,.14,C["wood"],position=(0,0,.55)),
               box(3.2,.12,.55,C["dark_wood"],position=(0,-.3,.65)))
    # Climbing vines and leaf clusters wrap two posts and spill onto the rafters.
    for x in (-2,2):
        for z in (.6,1.2,1.8,2.4):
            garden.add(sphere(.18,C["leaf"],segments=8,rings=5,
                              position=(x+(.18 if z%1.2 else -.12),-2.5,z)))
    for x in (-1.5,-.5,.5,1.5):
        garden.add(sphere(.2,C["light_leaf"],segments=8,rings=5,
                          position=(x,2.2,2.8)))
    for position in ((-2.35,-2.8,0),(2.35,-2.8,0)):
        garden.add(create_tropical_pot(position))
    return garden


def create_geometric_garden():
    garden=Node("East Geometric Garden",position=(14,1,0))
    garden.add(box(6.2,5.4,.14,C["stone"]),
               box(5.8,5.0,.08,"#8DA873",position=(0,0,.14)))
    for x in (-2.25,0,2.25):
        garden.add(box(.65,.65,.1,"#D9C8AC",position=(x,0,.23),rotation=(0,0,45)))
    for y in (-1.9,1.9):
        for x in (-2.4,2.4):
            garden.add(box(.9,.18,.16,C["wood"],position=(x,y,.22)))
            garden.add(create_tropical_pot((x,y,.2)))
    for i,color in enumerate(("#E76F51","#F4C542","#F2A6B3","#F4F0E8")):
        x=-1.5+i
        garden.add(sphere(.25,C["stone"],segments=8,rings=5,position=(x,-1,.25)),
                   sphere(.18,color,segments=8,rings=5,position=(x,1,.28)))
    return garden


def create_screen_art():
    art=Node("Sunset Screen Art",position=(12,-13,0))
    # Flat colored polygons sit just in front of the cinema screen.
    def face(points,color,name):
        return custom_mesh(points,[[0,1,2,3]],color,name=name,position=(0,2.72,1.75))
    # Sky bands start above the mountain silhouettes so depth sorting cannot hide them.
    for z0,z1,color in ((1.08,1.95,"#F5B76B"),(1.95,2.85,"#E78D79"),(2.85,3.8,"#806B83")):
        art.add(face([[-4.7,0,z0],[4.7,0,z0],[4.7,0,z1],[-4.7,0,z1]],color,"Sunset Sky Band"))
    art.add(custom_mesh([[-4.7,2.72,1.75],[-4.7,2.72,3.35],[-1.2,2.72,1.75],
                         [-1.2,2.72,1.75],[1.1,2.72,3.1],[4.7,2.72,1.75]],
                        [[0,1,2],[3,4,5]],"#76516D",name="Distant Mountains"))
    art.add(sphere(.72,"#FFD66E",segments=16,rings=8,position=(0,2.69,4.1)))
    art.add(custom_mesh([[-4.7,2.70,1.75],[-2.6,2.70,2.75],[0,2.70,1.75],[0,2.70,1.75],
                         [2.2,2.70,2.65],[4.7,2.70,1.75]],[[0,1,2],[3,4,5]],"#3E5D52",name="Near Mountains"))
    return art


def create_beanbags():
    seats=Node("Cinema Bean Bags",position=(12,-13,0))
    for x,color in ((4.7,"#D94C42"),(6.1,"#3977A8"),(3.3,"#E4B834")):
        seats.add(sphere(.78,color,segments=12,rings=8,position=(x,-2.4,.5),scale=(1,1,.5)))
    return seats


def create_pool_props():
    props=Node("Pool Ornaments",position=(-12,13,0))
    # Two rings float just above the animated water surface.
    for x,y,colors in ((-3,1,("#D94C42","#F7F0E1")),(2,1.2,("#E4B834","#F7F0E1"))):
        for i in range(8):
            a=(i+.5)*np.pi/4
            props.add(sphere(.31,colors[i%2],segments=8,rings=5,
                             position=(x+.35*np.cos(a),y+.35*np.sin(a),1.15),scale=(1,1,.35)))
        props.add(cylinder(.20,.025,"#46B5CF",segments=12,position=(x,y,1.12)))
    props.add(_umbrella((-5.6,-3.8,.1),radius=1.05),_umbrella((5.6,-3.8,.1),radius=1.05))
    return props


def create_site_ornaments():
    site=Node("Site Ornaments")
    site.add(create_plaza(), create_dining_set((-15,2,0)),
             create_dining_set((-11,-3,0)), create_dining_set((-17,6,0)),
             create_flags(), create_pool_props(), create_screen_art(), create_beanbags(),
             create_signpost(), create_pergola(), create_geometric_garden(),
             create_trash_bin((-5,-10,0),"#4D8A55","Green Waste Bin"),
             create_trash_bin((-3.8,-10,0),"#E4B834","Yellow Recycling Bin"))
    # Matching planters mark the corners of the three principal buildings.
    for x in (-6.6,6.6):
        for y in (-4.8,4.8):
            site.add(create_tropical_pot((x,y,0)))
    for x in (6.2,17.8):
        for y in (8.8,17.2):
            site.add(create_tropical_pot((x,y,0)))
    for x in (5.5,18.5):
        for y in (-17.5,-8.5):
            site.add(create_tropical_pot((x,y,0)))
    # Near-continuous planted borders follow the inside of all four fences.
    for y in (18,-18):
        for x in np.arange(-17,18,3.4):
            if abs(x) < 5 and y == -18:
                continue
            if abs(x) < 2.5 and y == 18:
                continue
            site.add(_flower_planter((float(x),y,0)))
    for x in (-18,18):
        for y in np.arange(-16,17,3.2):
            if abs(y) < 3 or abs(y) > 14.5:
                continue
            site.add(_flower_planter((x,float(y),0),rotation=90))
    return site


class DecorativeLights(Node):
    def __init__(self):
        super().__init__("Decorative Hanging Lights")
        self.bulbs=[]
        # Poles and curved strands follow the rear, front, side fences, and food stalls.
        def add_span(p1,p2):
            x1,y1=p1; x2,y2=p2
            t=np.linspace(0,1,30)
            px=x1+(x2-x1)*t; py=y1+(y2-y1)*t
            pz=3.5-.6*np.sin(np.pi*t)
            verts=[]
            for xx,yy,zz in zip(px,py,pz):
                verts.extend([[xx-.025,yy,zz],[xx+.025,yy,zz]])
            faces=[[2*i,2*i+1,2*i+3,2*i+2] for i in range(29)]
            self.add(custom_mesh(verts,faces,"#654632",name="Curved Light Cable"))
            for frac in (.25,.5,.75):
                xx=x1+(x2-x1)*frac; yy=y1+(y2-y1)*frac
                zz=3.5-.6*np.sin(np.pi*frac)
                bulb=sphere(.17,C["lamp_off"],segments=8,rings=6,
                            position=(xx,yy,zz-.1),name="Festoon Bulb")
                bulb.mesh.emissive=False; self.bulbs.append(bulb); self.add(bulb)
        for y in (20.3,-20.3):
            xs=[x for x in range(-18,19,4) if not (y < 0 and abs(x)<4)]
            for x in xs:
                self.add(cylinder(.075,3.5,C["dark_wood"],position=(x,y,0)))
            for a,b in zip(xs,xs[1:]):
                if b-a <= 4: add_span((a,y),(b,y))
        for x in (-20.3,20.3):
            ys=list(range(-18,19,4))
            for y in ys:
                self.add(cylinder(.075,3.5,C["dark_wood"],position=(x,y,0)))
            for a,b in zip(ys,ys[1:]): add_span((x,a),(x,b))
        xs=list(range(-18,-5,4))
        for x in xs:
            self.add(cylinder(.075,3.5,C["dark_wood"],position=(x,-9.5,0)))
        for a,b in zip(xs,xs[1:]): add_span((a,-9.5),(b,-9.5))
        # Under-eave bulbs follow the roof perimeter and leave the solar array clear.
        for x in range(-5,6):
            for y in (-3.7,3.7):
                bulb=sphere(.075,C["lamp_off"],segments=8,rings=6,position=(x,y,4.08),name="Cafe Eave Bulb")
                self.bulbs.append(bulb); self.add(bulb)
        for y in range(-3,4):
            for x in (-5.7,5.7):
                bulb=sphere(.075,C["lamp_off"],segments=8,rings=6,position=(x,y,4.08),name="Cafe Eave Bulb")
                self.bulbs.append(bulb); self.add(bulb)
        for x in (-2.15,2.15):
            bulb=sphere(.09,C["lamp_off"],segments=8,rings=6,
                        position=(x,-20.12,4.4),name="Entrance Lantern Bulb")
            self.bulbs.append(bulb); self.add(bulb)
        for center in (-17,-12,-7):
            for dx in (-1.65,1.65):
                bulb=sphere(.105,C["lamp_off"],segments=8,rings=6,
                            position=(center+dx,-14.72,1.79),name="Stall Lantern Bulb")
                self.bulbs.append(bulb); self.add(bulb)
        self.glow = None
        self.inner_glow = None
    def attach_glow(self, ax):
        xyz = np.asarray([bulb.position for bulb in self.bulbs], dtype=float)
        # Matplotlib's 3D scatter is projected on every draw, so these halos
        # stay attached to their world positions as the camera orbits.
        self.glow = ax.scatter(xyz[:,0],xyz[:,1],xyz[:,2],s=60,color="#FFDA82",
                               alpha=.08,edgecolors="none",depthshade=False,zorder=7)
        self.inner_glow = ax.scatter(xyz[:,0],xyz[:,1],xyz[:,2],s=15,color="#FFF4C2",
                                     alpha=.10,edgecolors="none",depthshade=False,zorder=8)
        self.glow.set_visible(False)
        self.inner_glow.set_visible(False)
    def set_night(self, enabled, redraw=True):
        for bulb in self.bulbs:
            bulb.mesh.color="#FFF4C2" if enabled else "#C2C5C4"
            bulb.mesh.emissive=bool(enabled)
            bulb.scale=(1.15,1.15,1.15) if enabled else (1,1,1)
        if self.glow is not None:
            self.glow.set_visible(bool(enabled))
            self.inner_glow.set_visible(bool(enabled))
        if redraw and self.scene is not None:
            self.scene.draw()
