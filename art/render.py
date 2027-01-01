"""Render every sprite with Blender's Cycles. usage: python render.py <out folder> [name prefix ...]   (needs: pip install bpy pillow)"""
import sys,os
import kit,models
out=sys.argv[1]; pats=sys.argv[2:]; kit.setup(); os.makedirs(out,exist_ok=True); n=0
for k,(half,px,rot,f) in models.A.items():
    if pats and not any(k.startswith(p) for p in pats): continue
    kit.clear(); f(); kit.render(f'{out}/{k}.png',half,px,rot); n+=1
print('rendered',n)
