"""Metric room-local primitives batched into editable Blender meshes."""
from functools import lru_cache
from math import cos, sin, pi
from pathlib import Path

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parent
COLORS = dict(brick='dbab98', concrete='c9c6bf', stone='eee6d6', plaster='eeeae1',
              tile='eee9e4', oak='ffedcd', walnut='9c7052', grass='749450',
              steel='44494e', chrome='bec3ca', black='141619', rubber='303135',
              white='faf9f5', red='bb142c', glass='9ccdda', light='fff5df',
              slate='41454c', gold='e9ab58', denim='415674', green='53865b',
              window='364958', curtain='6086a0', ceiling='dfdad3', felt='31363a')
TEXTURES = dict(brick=('brick.jpg', 2.9), concrete=('concrete.jpg', 4),
                stone=('concrete.jpg', 2), tile=('tile.jpg', 3),
                oak=('ash.jpg', 1.7), walnut=('oak.jpg', 1.7),
                plaster=('plaster.jpg', 3.5), ceiling=('ceiling.jpg', 2),
                felt=('mat.jpg', 2.4))


def bake_contact(objects):
    """Bake short-range visibility in room coordinates. Leave moving doors out."""
    points, faces = [], []
    for obj in objects:
        mesh = obj.data
        offset = len(points)
        points.extend(v.co.copy() for v in mesh.vertices)
        faces.extend([offset+i for i in f.vertices] for f in mesh.polygons
                     if mesh.materials[f.material_index].name not in ('glass','curtain'))
    tree = BVHTree.FromPolygons(points, faces)
    for obj in objects:
        mesh = obj.data
        colors = mesh.color_attributes.new(name='Contact', type='BYTE_COLOR', domain='CORNER')
        mesh.color_attributes.active_color = colors
        for face in mesh.polygons:
            normal = face.normal
            center = face.center
            name = mesh.materials[face.material_index].name
            lit = name in ('glass','curtain','light') or len(face.vertices)==3
            u = normal.orthogonal().normalized()
            v = normal.cross(u)
            directions = [(normal*.48 + u*cos(i*pi/5) + v*sin(i*pi/5)).normalized()
                          for i in range(10)] if not lit else []
            for j in face.loop_indices:
                value = 1.
                if not lit:
                    p = mesh.vertices[mesh.loops[j].vertex_index].co
                    start = p.lerp(center,.023)+normal*.003
                    occlusion = 0.
                    for ray in directions:
                        distance = tree.ray_cast(start, ray, 1.35)[3]
                        if distance is not None:
                            occlusion += 1/(1+distance*3)
                    value=max(.16,1-occlusion*.103)
                colors.data[j].color=(value,value,value,1)


@lru_cache(None)
def material(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    rgb = bytes.fromhex(COLORS.get(name, name.removeprefix('#')))
    color = (*(pow(v / 255, 2.2) for v in rgb), 1.0)
    m.diffuse_color = color
    nodes = m.node_tree.nodes
    bs = nodes.get("Principled BSDF")
    bs.inputs['Base Color'].default_value = color
    bs.inputs['Roughness'].default_value = dict(
        glass=.12, window=.18, chrome=.22, tile=.32, steel=.39).get(name, .65)
    if name in ('steel', 'chrome', 'window'):
        bs.inputs['Metallic'].default_value = .68
    if name in ('glass','curtain'):
        bs.inputs['Alpha'].default_value = .09 if name=='glass' else .42
        m.surface_render_method = 'BLENDED'
    if name == 'light':
        bs.inputs['Emission Color'].default_value = color
        bs.inputs['Emission Strength'].default_value = 3
    if name in TEXTURES:
        image = nodes.new('ShaderNodeTexImage')
        image.image = bpy.data.images.load(str(ROOT / TEXTURES[name][0]), check_existing=True)
        image.location = (-580, 210)
        m.node_tree.links.new(image.outputs['Color'], bs.inputs['Base Color'])
    return m


class Room:
    def __init__(self, spec):
        self.spec = spec
        self.collection = bpy.data.collections.new(spec['name'])
        bpy.context.scene.collection.children.link(self.collection)
        self.solids = []
        self.vertices, self.faces, self.indices, self.slots = [], [], [], {}

    def append(self, name, vertices, faces):
        offset = len(self.vertices)
        self.vertices.extend(vertices)
        index = self.slots.setdefault(name, len(self.slots))
        for face in faces:
            self.faces.append(tuple(i + offset for i in face))
            self.indices.append(index)

    def box(self, material, x, y, z, width, depth, height, a=0, solid=False):
        c, s = cos(a), sin(a)
        points = [(x+u*c-v*s, y+u*s+v*c, z+h)
                  for h in (-height/2, height/2)
                  for u, v in ((-width/2,-depth/2), (width/2,-depth/2),
                               (width/2,depth/2), (-width/2,depth/2))]
        self.append(material, points, [(3,2,1,0), (4,5,6,7), (0,1,5,4),
                                      (1,2,6,5), (2,3,7,6), (3,0,4,7)])
        if solid and z-height/2 < 1.82 and z+height/2 > .09:
            self.solids.append([x,y,width,depth,a])

    def beam(self, material, start, end, radius):
        p, q = Vector(start), Vector(end)
        axis = (q-p).normalized()
        u = axis.orthogonal().normalized()*radius
        v = axis.cross(u)
        n = 8 if radius < .055 else 16
        ring = [u*cos(i*2*pi/n) + v*sin(i*2*pi/n) for i in range(n)]
        points = [tuple(center + r) for center in (p, q) for r in ring]
        sides = [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        self.append(material, points, [*sides, range(n-1,-1,-1), range(n,2*n)])

    def oval(self, name, x,y,z, rx,ry,rz, angle=0):
        n = 9
        points = [(x,y,z-rz)]
        faces = []
        for k in range(1,5):
            lat = pi*(k/5-.5)
            for j in range(n):
                a = j*2*pi/n
                u,v = rx*cos(lat)*cos(a),ry*cos(lat)*sin(a)
                points.append((x+u*cos(angle)-v*sin(angle),
                               y+v*cos(angle)+u*sin(angle), z+rz*sin(lat)))
                i = 1+(k-1)*n+j
                b = 1+(k-1)*n+(j+1)%n
                if k==1:
                    faces.append((0,b,i))
                else:
                    faces.append((i-n,b-n,b,i))
                if k==4:
                    faces.append((i,b,4*n+1))
        points.append((x,y,z+rz))
        self.append(name,points,faces)

    def cyl(self, material, x, y, z, radius, height, axis='z', solid=False):
        half = Vector({'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[axis])*(height/2)
        p = Vector((x,y,z))
        self.beam(material, p-half, p+half, radius)
        if solid and z-abs(half.z)-radius < 1.82:
            self.solids.append([x,y,height if axis=='x' else radius*2,
                                height if axis=='y' else radius*2,0])

    def text(self, string, material, x, y, z, size, a=0):
        curve = bpy.data.curves.new('Type', 'FONT')
        curve.body = string
        curve.size = size
        curve.align_x = 'CENTER'
        curve.align_y = 'CENTER'
        curve.resolution_u = 4
        obj = bpy.data.objects.new('Type',curve)
        self.collection.objects.link(obj)
        evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mesh = evaluated.to_mesh()
        transform = Matrix.Translation((x,y,z)) @ Matrix.Rotation(a,4,'Z') @ Matrix.Rotation(pi/2,4,'X')
        self.append(material,[tuple(transform @ v.co) for v in mesh.vertices],
                    [tuple(p.vertices) for p in mesh.polygons])
        evaluated.to_mesh_clear()
        bpy.data.objects.remove(obj,do_unlink=True)
        bpy.data.curves.remove(curve)

    def finish(self, part):
        name = f"{self.spec['id']}_{part}"
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.vertices,[],self.faces)
        for slot in self.slots:
            mesh.materials.append(material(slot))
        mesh.polygons.foreach_set("material_index",self.indices)
        mesh.update()
        uv = mesh.uv_layers.new()
        scales = {v:TEXTURES[k][1] for k,v in self.slots.items() if k in TEXTURES}
        for poly in mesh.polygons:
            scale = scales.get(poly.material_index)
            if not scale:
                continue
            nx,ny,nz = map(abs,poly.normal)
            i,j = (0,1) if nz>.7 else (1,2) if nx>ny else (0,2)
            for index in poly.loop_indices:
                v = self.vertices[mesh.loops[index].vertex_index]
                uv.data[index].uv = (v[i]/scale,v[j]/scale)
        obj = bpy.data.objects.new(name,mesh)
        self.collection.objects.link(obj)
        obj.location = (self.spec['x'],self.spec['y'],.065)
        obj.rotation_euler.z = self.spec['angle']
        self.vertices, self.faces, self.indices, self.slots = [], [], [], {}
        return obj
