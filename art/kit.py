"""Modelling kit for Core Siege sprites. Units are game pixels (a tile is 32). +X is forward."""
import bpy, math, random
from mathutils import Vector
K=.1
S=bpy.context.scene
def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global S; S=bpy.context.scene
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=48; S.cycles.use_denoising=True
    S.cycles.max_bounces=5; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False
    S.render.film_transparent=True; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
    S.view_settings.view_transform='Standard'; S.view_settings.look='None'
    S.render.use_persistent_data=False
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputWorld'); bg=nt.nodes.new('ShaderNodeBackground'); tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position=.0; cr.color_ramp.elements[0].color=(.05,.07,.13,1)
    cr.color_ramp.elements[1].position=1; cr.color_ramp.elements[1].color=(1,1,1,1)
    e=cr.color_ramp.elements.new(.45); e.color=(.16,.22,.36,1); e=cr.color_ramp.elements.new(.8); e.color=(.55,.64,.8,1)
    nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.75; nt.links.new(bg.outputs[0],out.inputs[0])
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; co=bpy.data.objects.new('cam',cam); co.location=(0,0,60); S.collection.objects.link(co); S.camera=co; cam.clip_end=200
    for n in ('sun','rim'):
        l=bpy.data.lights.new(n,'SUN'); o=bpy.data.objects.new(n,l); S.collection.objects.link(o)
KEEP={'cam','sun','rim'}
def clear():
    for o in list(bpy.data.objects):
        if o.name not in KEEP: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
    for c in list(bpy.data.curves): bpy.data.curves.remove(c)
def lights(rot):
    s=bpy.data.objects['sun']; r=bpy.data.objects['rim']
    def aim(o,frm): o.rotation_euler=(-Vector(frm)).to_track_quat('-Z','Y').to_euler()
    if rot: aim(s,(.45,.0,1)); s.data.energy=2.6; s.data.angle=.5; aim(r,(-.9,0,.55)); r.data.energy=.7
    else:   aim(s,(-.75,.85,1)); s.data.energy=3.6; s.data.angle=.18; aim(r,(.9,-.8,.5)); r.data.energy=.6
    s.data.color=(1,.95,.86); r.data.color=(.55,.75,1)
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
M_={}
def mat(h,metal=0,rough=.38,emit=0,coat=.35,noise=0):
    k=(h,metal,rough,emit,coat,noise)
    if k in M_: return M_[k]
    m=bpy.data.materials.new(str(k)); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; c=lin(h)+[1]
    b.inputs['Base Color'].default_value=c; b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.15
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if noise:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=noise; n.inputs['Detail'].default_value=5
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66
        r.color_ramp.elements[0].color=[x*.45 for x in c[:3]]+[1]; r.color_ramp.elements[1].color=[min(1,x*1.35) for x in c[:3]]+[1]
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.12; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    M_[k]=m; return m
def fin(o,m,bev=0,sub=0,smooth=True):
    o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev*K; b.segments=4; b.limit_method='ANGLE'; b.angle_limit=.6
    if sub: b=o.modifiers.new('s','SUBSURF'); b.levels=b.render_levels=sub
    if smooth: o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    return o
def _rot(o,r): o.rotation_euler=[math.radians(a) for a in r]
def ball(x,y,z,r,m,s=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=r*K,location=(x*K,y*K,z*K)); o=bpy.context.object; o.scale=s; _rot(o,rot); return fin(o,m)
def cyl(x,y,z,r,h,m,bev=.8,rot=(0,0,0),r2=None,n=48):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r*K,radius2=(r if r2 is None else r2)*K,depth=h*K,location=(x*K,y*K,z*K)); o=bpy.context.object; _rot(o,rot); return fin(o,m,bev)
def barrel(x0,x1,y,z,r,m,bev=.4,r2=None): return cyl((x0+x1)/2,y,z,r,abs(x1-x0),m,bev,(0,90,0),r2)
def tor(x,y,z,R,r,m,rot=(0,0,0),s=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_segments=56,minor_segments=14,major_radius=R*K,minor_radius=r*K,location=(x*K,y*K,z*K)); o=bpy.context.object; _rot(o,rot); o.scale=s; return fin(o,m)
def box(x,y,z,lx,ly,lz,m,bev=1.5,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x*K,y*K,z*K)); o=bpy.context.object; o.scale=(lx*K,ly*K,lz*K); _rot(o,rot); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,min(bev,min(lx,ly,lz)*.48))
def plate(pts,z,h,m,bev=1.2):
    """Extruded outline (rounded by the bevel)."""
    n=len(pts); v=[(a*K,b*K,(z-h/2)*K) for a,b in pts]+[(a*K,b*K,(z+h/2)*K) for a,b in pts]
    f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new('p',me); S.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    return fin(o,m,bev)
def tube(pts,r,m,taper=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r*K; c.bevel_resolution=5; c.use_fill_caps=True; c.resolution_u=10
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=min(4,len(pts))
    for i,p in enumerate(pts): s.points[i].co=(p[0]*K,p[1]*K,p[2]*K,1); s.points[i].radius=1 if not taper else 1+(taper-1)*i/(len(pts)-1)
    o=bpy.data.objects.new('t',c); S.collection.objects.link(o); c.materials.append(m); return o
def rock(x,y,z,r,m,seed,s=(1,1,.8),amp=.28):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=r*K,location=(x*K,y*K,z*K)); o=bpy.context.object; o.scale=s
    from mathutils import noise
    off=Vector((seed*7.3,seed*3.1,seed*1.7))
    for v in o.data.vertices:
        d=v.co.normalized(); n=noise.noise(d*1.3+off)*amp+noise.noise(d*3.2+off)*amp*.4+abs(noise.noise(d*2+off))*amp*.5
        v.co=d*r*K*(1+n)
    return fin(o,m)
def ring(n,R,fn,a0=0):
    for i in range(n):
        a=a0+i*2*math.pi/n; fn(math.cos(a)*R,math.sin(a)*R,a,i)
def render(path,half,px=3,rot=True):
    lights(rot); S.camera.data.ortho_scale=half*2*K; n=int(round(half*2*px)); S.render.resolution_x=S.render.resolution_y=n; S.render.resolution_percentage=100
    S.render.filepath=path; bpy.ops.render.render(write_still=True)
