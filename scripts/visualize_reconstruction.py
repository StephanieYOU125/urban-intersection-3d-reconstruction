#!/usr/bin/env python3
"""Visualize a COLMAP sparse model (text points + binary images); no metric alignment assumed."""
from pathlib import Path
import argparse, struct, math, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

p=argparse.ArgumentParser(); p.add_argument('--model-dir',required=True,type=Path); p.add_argument('--outdir',required=True,type=Path); a=p.parse_args(); a.outdir.mkdir(parents=True,exist_ok=True)
xyz=[]; rgb=[]; errors=[]; tracks=[]
with (a.model_dir/'points3D.txt').open() as f:
    for l in f:
        if l.startswith('#') or not l.strip(): continue
        v=l.split(); xyz.append(list(map(float,v[1:4]))); rgb.append(list(map(int,v[4:7]))); errors.append(float(v[7])); tracks.append((len(v)-8)//2)
xyz=np.array(xyz); rgb=np.array(rgb,dtype=np.uint8); errors=np.array(errors); tracks=np.array(tracks)
centers=[]; ups=[]
with (a.model_dir/'images.bin').open('rb') as f:
    n=struct.unpack('<Q', f.read(8))[0]
    for _ in range(n):
        vals=struct.unpack('<idddddddi',f.read(64)); w,x,y,z=vals[1:5]; t=np.array(vals[5:8]);
        R=np.array([[1-2*y*y-2*z*z,2*x*y-2*w*z,2*x*z+2*w*y],[2*x*y+2*w*z,1-2*x*x-2*z*z,2*y*z-2*w*x],[2*x*z-2*w*y,2*y*z+2*w*x,1-2*x*x-2*y*y]])
        centers.append(-R.T@t); ups.append(-R.T[:,1]);
        while True:
            b=f.read(1)
            if b==b'\0': break
            if not b: raise EOFError('Invalid COLMAP image name')
        m=struct.unpack('<Q',f.read(8))[0]; f.seek(24*m,1)
centers=np.array(centers); ups=np.array(ups); origin=np.mean(centers,axis=0)
_,_,V=np.linalg.svd(centers-origin,full_matrices=False); normal=V[-1]; normal*=np.sign(normal@ups.mean(axis=0)); axis=V[0]; cross=np.cross(normal,axis); basis=np.stack([axis,cross,normal],axis=1)
X=(xyz-origin)@basis; C=(centers-origin)@basis
# Suppress the outermost radial outliers for readable visualizations only.
radius=np.linalg.norm(X[:,:2],axis=1); cutoff=np.percentile(radius,98.5); visible=radius<=cutoff
P=X[visible]; colors=rgb[visible]; points=len(xyz); view_n=len(P)
meta=dict(points=points,registered_images=len(C),mean_reprojection_error_px=float(errors.mean()),max_reprojection_error_px=float(errors.max()),mean_track_length=float(tracks.mean()),display_points=view_n,display_radial_percentile=98.5,coordinate_system='estimated camera-center plane; arbitrary SfM scale and orientation')
(a.outdir/'reconstruction_metrics.json').write_text(json.dumps(meta,indent=2)+'\n')
print(meta,flush=True)
BG='#101820'; FG='#eaf1f5'; muted='#96a8b4'; orange='#ffad57'; blue='#62c4d5'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.titleweight':'bold','figure.facecolor':BG,'axes.facecolor':BG,'text.color':FG,'axes.labelcolor':FG,'xtick.color':muted,'ytick.color':muted,'axes.edgecolor':'#354550','savefig.facecolor':BG})
# Make projection orthographic. All visible points are drawn; sorted by viewing depth.
def project(pos,az,el):
    h=np.array([math.cos(az),math.sin(az),0]); v=np.array([-math.sin(az)*math.sin(el),math.cos(az)*math.sin(el),math.cos(el)]); d=np.cross(h,v)
    return pos@h,pos@v,pos@d

def plot_view(az,el,path,title,caption,show_cameras=False):
    u,v,d=project(P,az,el); order=np.argsort(d); fig,ax=plt.subplots(figsize=(11,7.2),dpi=150); fig.subplots_adjust(left=.06,right=.94,bottom=.12,top=.84)
    ax.scatter(u[order],v[order],c=colors[order]/255.,s=.64,linewidths=0,alpha=.91,rasterized=True)
    if show_cameras:
        cu,cv,_=project(C,az,el); ax.scatter(cu,cv,s=9,c=orange,edgecolors='none',alpha=.93,label=f'{len(C)} camera centers'); ax.legend(loc='upper right',facecolor=BG,labelcolor=FG,edgecolor='#445560',fontsize=10)
    ax.set_aspect('equal'); ax.set_xlim(-cutoff*1.08,cutoff*1.08); vy=np.quantile(np.abs(v),.997); ax.set_ylim(-max(vy*1.15,cutoff*.30),max(vy*1.15,cutoff*.30)); ax.axis('off')
    fig.text(.06,.95,title,fontsize=24,weight='bold',va='top'); fig.text(.06,.88,caption,fontsize=12,color=muted,va='top'); fig.text(.06,.045,f'{view_n:,} of {points:,} points shown • outermost 1.5% plan-radius omitted for display • unscaled SfM coordinates',fontsize=10,color=muted)
    fig.savefig(path); plt.close(fig)

plot_view(.65,.52,a.outdir/'01_sparse_reconstruction.png','Sparse reconstruction | Taipei urban intersection','Orthographic 3D view of the reconstructed RGB point cloud',True)
plot_view(0,math.pi/2,a.outdir/'02_camera_coverage.png','Camera coverage | plan projection','Projection onto the estimated camera-center plane; no geographic orientation implied',True)
print('Static views written',flush=True)
# Quality summary
settings=[(4,2),(2,3),(1,5)]; counts=[int(((errors<=e)&(tracks>=t)).sum()) for e,t in settings]
fig,axes=plt.subplots(1,2,figsize=(12,6.5),dpi=150); fig.subplots_adjust(left=.10,right=.95,bottom=.20,top=.76,wspace=.35)
fig.text(.06,.94,'Sparse reconstruction | geometric quality',fontsize=23,weight='bold'); fig.text(.06,.875,f'{points:,} points  /  {len(C)} registered images  /  Mean track length {tracks.mean():.2f}',color=muted,fontsize=12)
ax=axes[0]; ax.hist(errors,bins=np.linspace(0,4,41),color=blue,edgecolor=BG,linewidth=.35); ax.axvline(errors.mean(),color=orange,ls='--',lw=2,label=f'Mean {errors.mean():.3f} px'); ax.legend(facecolor=BG,labelcolor=FG,edgecolor='#445560'); ax.set_title('Reprojection error',loc='left'); ax.set_xlabel('Error (pixels)'); ax.set_ylabel('3D points'); ax.grid(axis='y',alpha=.13)
ax=axes[1]; yy=np.arange(3); bars=ax.barh(yy,[c/points*100 for c in counts],color=[blue,'#429cae','#286e84']); ax.set_yticks(yy,labels=['≤ 4 px, track ≥ 2','≤ 2 px, track ≥ 3','≤ 1 px, track ≥ 5']); ax.invert_yaxis(); ax.set_xlim(0,115); ax.set_xlabel('Retained points (%)'); ax.set_title('Filtering sensitivity',loc='left'); ax.grid(axis='x',alpha=.13)
for bar,c in zip(bars,counts): ax.text(bar.get_width()+1,bar.get_y()+bar.get_height()/2,f'{100*c/points:.1f}%\n{c:,}',va='center',color=FG,fontsize=10)
fig.text(.06,.055,'Reprojection error measures image-space consistency, not metric 3D accuracy. Thresholds are illustrative.',color=muted,fontsize=11)
fig.savefig(a.outdir/'03_reconstruction_quality.png'); plt.close(fig)
print('Quality figure written',flush=True)
# GIF: render a deterministic sample of the already cropped RGB point cloud using depth-ordered rasterization.
W,H=900,630; rng=np.random.default_rng(42); idx=rng.choice(len(P),min(180000,len(P)),replace=False); Q=P[idx]; Qc=colors[idx]
from PIL import ImageDraw,ImageFont
try:
    bold=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',25); regular=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',15)
except OSError:
    bold=ImageFont.load_default(); regular=ImageFont.load_default()
frames=[]; half=cutoff*1.12; scale=min((W-70)/(2*half),(H-100)/(2*half*.75)); elev=.58
for j in range(60):
    az=2*np.pi*j/60; u,v,d=project(Q,az,elev); ord=np.argsort(d); xx=np.rint(W/2+scale*u[ord]).astype(int); yy=np.rint(H/2+20-scale*v[ord]).astype(int); ok=(xx>0)&(xx<W-1)&(yy>80)&(yy<H-32); im=np.empty((H,W,3),dtype=np.uint8); im[:]=[16,24,32]; im[yy[ok],xx[ok]]=Qc[ord][ok]; pic=Image.fromarray(im); draw=ImageDraw.Draw(pic); draw.text((26,17),'Urban intersection | sparse 3D reconstruction',fill=(234,241,245),font=bold); draw.text((26,52),f'{points:,} reconstructed points • RGB point cloud • 360° orthographic rotation',fill=(150,168,180),font=regular); draw.text((26,H-24),'Display sample: 180,000 points; arbitrary SfM scale',fill=(150,168,180),font=regular); frames.append(pic.quantize(colors=128));
frames[0].save(a.outdir/'04_pointcloud_rotation.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=False,disposal=2)
print('GIF written',flush=True)
