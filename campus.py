"""Build with Blender 5: blender -b --factory-startup --python-exit-code 1 -P campus.py"""
import json
import sys
from importlib import import_module
from math import pi
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geometry import Room, ROOT

VENUES = [
    dict(id='scott', name='Traditions at Scott', osm='Scott House',
         x=-14,y=33,angle=pi/2,width=48,depth=32,height=5.2),
    dict(id='rec', name='North Recreation Center', osm='North Recreation Center',
         x=18,y=129,angle=0,width=40,depth=24,height=14),
    dict(id='curl', name='Curl Market', osm='Curl Hall',
         x=163,y=30,angle=-pi/2,width=34,depth=21,height=4.6),
]


def facade(s):
    spec = s.spec
    w,d,h = spec['width'],spec['depth'],spec['height']
    rec = spec['id']=='rec'
    curl = spec['id']=='curl'
    s.box('tile',0,d/2,-.055,w,d,.11)
    s.box('plaster',0,d/2,h+.15,w+.4,d+.4,.3)
    s.box('plaster',0,d,h/2,w,.3,h,solid=True)
    s.box('brick',0,d+.19,h/2,w+.3,.16,h)
    s.box('stone',0,-3,.008,11,6,.075)
    s.box('steel',0,-.1,.057,3,.4,.045)
    s.box('glass',0,0,(h+2.75)/2,3,.035,h-2.75)
    s.box('steel',0,0,2.77,3.3,.34,.18)
    for side in [-1,1]:
        half = w/2-1.5
        mid = side*(1.5+half/2)
        s.box('glass',mid,0,h/2,half,.045,h,solid=True)
        s.box('concrete',mid,0,.12,half,.32,.24,solid=True)
        count = round(half/1.76)
        for i in range(count+1):
            x = side*(1.5+i*half/count)
            s.box('steel',x,0,h/2,.10,.25,h)
            if i%3==0 and i>0 and not rec:
                s.box('brick',x,-.08,h/2,.64,.68,h,solid=True)
                s.box('stone',x,-.08,.52,.76,.78,1.04)
                s.box('stone',x,-.08,h-.35,.79,.85,.16)
        s.box('glass' if rec or curl else 'brick',side*w/2,d/2,h/2,.18,d,h,solid=True)
        if not rec and not curl:
            s.box('plaster',side*(w/2-.13),d/2,h/2,.09,d,h)
        else:
            for i in range(0,d+1,2):
                s.box('steel',side*w/2,i,h/2,.32,.12,h)
        for z in ([1,2.8,4.1,5.3,6.9,8.5,10,11.7,13.5] if rec else [1,2.8,h-.24]):
            s.box('steel',mid,-.01,z,half,.18,.086)
            if rec or curl:
                s.box('steel',side*w/2,d/2,z,.29,d,.09)
        for i in range(3):
            s.box('steel',side*(1.5+i*.1),-.12,1.39,.064,.25,2.78,solid=True)
        s.box('steel',side*4.45,-2.8,1.8,.165,.165,3.6,solid=True)
        s.box('stone',side*4.45,-2.8,.21,.36,.36,.42)
        s.beam('chrome',(side*4.3,-3,3.73),(side*4.3,-.18,4.6),.028)
        for i in range(4):
            s.cyl('steel',side*(2.7+i*.97),-4.56,.445,.083,.89,solid=True)
            s.cyl('chrome',side*(2.7+i*.97),-4.56,.78,.085,.07)
    s.box('steel',0,-1.62,3.54,10.8,3.4,.23)
    s.box('walnut',0,-1.65,3.4,10.55,3.12,.08)
    for i in range(-5,6):
        s.cyl('light',i*.9,-2,3.35,.078,.036)
    s.box('red',0,-3.34,3.48,10.86,.066,.074)
    s.box('steel',0,-3.30,3.96,10.84,.19,.76)
    s.text(spec['name'].upper(),'light',0,-3.402,3.96,.485 if rec else .54)
    s.text('EXIT','red',0,.21,2.8,.23,pi)
    if rec:
        s.box('steel',0,0,11.45,w,.26,1.28)
        s.text('N O R T H    R E C R E A T I O N    C E N T E R','white',0,-.15,11.45,.84)
        s.box('brick',w/2-1.2,d-2,8,3.4,5.5,16)
        for i in range(-9,10):
            s.box('steel',2*i,d/2,h-.32,.1,d,.54)
    else:
        s.box('stone',0,d/2,h+.22,w+.8,d+.85,.35)
        if curl:
            s.box('window',0,d/2,h+2.7,w-.55,d-.55,4.6)
            for x in range(-16,17,2):
                s.box('chrome',x,.2,h+2.7,.075,.25,4.7)
            for i in range(18):
                s.box('oak',i*.42-16.57,-.14,h+2.7,.18,.68,4.8)
            s.box('steel',0,d/2,h+5.12,w+1,d+1,.36)
        else:
            scott_upper(s,w,d,h)


def scott_upper(s,w,d,h):
    s.box('window',0,d/2,h+2.07,w,d,3.58)
    for i in range(-12,13):
        s.box('steel',2*i,-.06,h+2,.11,.22,3.7)
        if i%3==0:
            s.box('brick',2*i,-.06,h+2,.64,.68,3.7)
    base=h+3.9
    s.box('brick',0,10.8,base+7.8,w,19,15.6)
    s.box('stone',0,d/2,base,w+.75,d+.75,.32)
    for side in [-1,1]:
        y=10.8+9.5*side
        for i in range(-7,8):
            x=i*3.16
            s.box('brick',x-1.45,y,base+7.8,.43,.58,15.6)
            for k in range(5):
                z=base+1.68+k*3.02
                s.box('steel',x,y+side*.06,z,2.15,.16,2.06)
                s.box('window',x,y+side*.16,z,1.98,.05,1.86)
                s.box('steel',x,y+side*.21,z,.064,.09,1.97)
                s.box('stone',x,y+side*.15,z-1.06,2.33,.38,.145)
        s.box('stone',0,y,base+15.6,w+.57,.72,.21)
    # The north wing reaches the plaza; the residential floors stay closed.
    s.box('brick',46,12,11.59,44,18,23.18,solid=True)
    s.box('stone',46,12,23.21,44.4,18.5,.3)
    for x in range(26,68,3):
        for k in range(7):
            z=1.95+3.22*k
            s.box('window',x,2.91,z,2.22,.23,2.28)
            s.box('steel',x,2.76,z,.087,.12,2.31)
            s.box('stone',x,2.85,z-1.17,2.41,.51,.15)


def doors(s):
    for side in [-1,1]:
        x=side*.75
        s.box('glass',x,-.045,1.34,1.46,.036,2.68)
        for offset in [-.713,.713]:
            s.box('steel',x+offset,-.045,1.34,.072,.11,2.68)
        for z in [.11,1.06,2.62]:
            s.box('chrome',x,-.045,z,1.5,.105,.125)
        s.box('red',x,-.108,1.07,1.44,.018,.075)
        s.text('AUTOMATIC','white',x,-.124,1.07,.07)
        s.finish(f'door_{side}')


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version=0
    scene=bpy.context.scene
    scene.unit_settings.system='METRIC'
    entries=VENUES[:int(sys.argv[-1])] if '--' in sys.argv else VENUES
    for entry in entries:
        s=Room(entry)
        facade(s)
        s.finish('shell')
        doors(s)
        import_module(entry['id']).build(s)
        s.finish('interior')
        entry['solids']=s.solids
    bpy.ops.object.light_add(type='SUN', location=(8,15,45))
    sun=bpy.context.object
    sun.data.energy=3
    sun.rotation_euler=(.68,.31,.45)
    scene.world=bpy.data.worlds.new('Ohio sky')
    scene.world.color=(.38,.48,.65)
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'NorthCampus.blend'),compress=True)
    bpy.ops.export_scene.gltf(filepath=str(ROOT/'public/campus.glb'),export_format='GLB',
                              export_animations=False,export_lights=False,export_yup=True)
    (ROOT/'public/venues.json').write_text(json.dumps(entries,indent=1)+'\n')


if __name__=='__main__':
    build()
