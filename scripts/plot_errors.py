# median error against RI_AO_RATIO: <collected_final.json> <png> <molecules or crystals>
import json,statistics as st,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,MultipleLocator
D=json.load(open(sys.argv[1])); R=['1.5','2','2.5','3','4']; X=[float(r) for r in R]
plt.rcParams.update({'font.family':['Liberation Sans','DejaVu Sans'],'font.size':9,'mathtext.fontset':'custom','mathtext.it':'Liberation Sans:italic','mathtext.rm':'Liberation Sans'})
V=[('base','Before','0.45','s'),('new','This pull request','#e07b00','o')]
def errs(kind,v,r):
    """|error| of every system that has a value for both versions, all ratios and the reference"""
    out={}
    for s,d in D[kind[0]].items():
        if kind[0]=='crystals' and not s.startswith(kind[1]): continue
        q=kind[-1]; W=('base','new','base7','new7') if kind[0]=='gw100' else ('base','new')
        x=[(d.get(k) or {}).get(q) for k in ['%s_%s'%(w,p) for w in W for p in R]+['ref']]
        if None not in x: out[s]=abs(d['%s_%s'%(v,r)][q]-d['ref'][q])
    return out
P=[(('gw100','HOMO'),'100 molecules (GW100):\n$G$₀$W$₀@PBE HOMO','meV',40,10),(('gw100','LUMO'),'100 molecules (GW100):\n$G$₀$W$₀@PBE LUMO','meV',40,10),
   (('gw100','EXX'),'100 molecules (GW100):\nHartree-Fock energy','meV/atom',20,5),(('gw100','Ec'),'100 molecules (GW100):\nRPA correlation energy','meV/atom',40,10),
   (('ae','E'),'15 molecules, all electrons:\nHartree-Fock energy','meV/molecule',None,None)] if sys.argv[3]=='molecules' else [
   (('crystals',('HSE06','PBE0','wB97'),'E'),'(N) systems: Total energy\nwith Hartree-Fock exchange','meV/atom',None,None),
   (('crystals',('RPA',),'Ec'),'(N) systems:\nRPA correlation energy','meV/atom',None,None),
   (('crystals',('GW','evGW','COHSEX'),'gap'),'(N) systems:\n$GW$ or COHSEX band gap','meV',None,None)]
mol=sys.argv[3]=='molecules'; row=2 if mol else 1
fig,ax=plt.subplots(row,3,figsize=(7.8,6.1 if mol else 3.7),sharex=True)
for k,(kind,name,unit,top,step) in enumerate(P):
    a=ax.flat[k]
    for v,l,c,m in V:
        e=[errs(kind,v,r) for r in R]; p=[(x,st.median(q.values())) for x,q in zip(X,e) if q]
        print(kind,l,' '.join('%g:%.1f(%d)'%(x,y,len(q)) for (x,y),q in zip(p,[q for q in e if q])))
        if not mol: a.plot(X,[st.mean(q.values()) for q in e],marker=m,ms=5,lw=1.5,color=c,label=l+', mean of all systems'); print(kind,l,'mean',' '.join('%.1f'%st.mean(q.values()) for q in e)); a.plot(*zip(*p),marker=m,mfc='white',ms=4,lw=1.2,ls='--',color=c,label=l+', median')
        elif p: a.plot(*zip(*p),marker=m,ms=5,lw=1.5,color=c,label=l+(', 30 grid points per orbital' if kind[0]=='gw100' else ''))
    if kind[0]=='gw100':
        for v,l,c,m in (('base7','Before, 7 grid points per orbital (default)','0.45','s'),('new7','This pull request, 7 grid points per orbital (default)','#e07b00','o')):
            y=[st.median(errs(kind,v,q).values()) for q in R]; print(kind,l,' '.join('%.2f'%t for t in y)); a.plot(X,y,marker=m,mfc='white',ms=4,lw=1.2,ls='--',color=c,label=l)
    a.grid(True,color='0.85',lw=.5); a.grid(True,which='minor',axis='x',color='0.92',lw=.4); a.set_axisbelow(True); a.set_ylim(0,top)
    if kind[0]=='ae': a.set_yscale('log'); a.set_ylim(.5,1e5); a.set_yticks([1,10,100,1000,10000,100000])
    if not mol: a.set_yscale('log'); a.set_ylim(.1 if k<2 else .5,200); a.set_yticks([1,10,100]); a.yaxis.set_major_formatter(FuncFormatter(lambda y,_:'%g'%y)); a.grid(True,which='minor',axis='y',color='0.93',lw=.4)
    if step: a.yaxis.set_major_locator(MultipleLocator(step))
    a.xaxis.set_major_locator(MultipleLocator(1)); a.xaxis.set_minor_locator(MultipleLocator(.5)); a.set_xlim(1.3,4.2)
    a.set_title('('+'abcdefghij'[k]+') '+name.replace('(N)','%d'%len(e[0])),loc='left',fontsize=9)
    a.set_ylabel(('Median |error| (%s)' if mol else '|Error| (%s)')%unit)
for a in ax.flat[-3:]: a.set_xlabel('RI_AO_RATIO (RI functions per orbital)' if mol else 'RI functions per orbital\n(RI_AO_RATIO)')
if mol: ax.flat[5].axis('off'); ax.flat[2].set_xlabel('RI_AO_RATIO (RI functions per orbital)'); ax.flat[2].tick_params(labelbottom=True)
h,l=ax.flat[0].get_legend_handles_labels()
box=dict(frameon=True,fancybox=False,edgecolor='black',facecolor='white',framealpha=1)
if mol: ax.flat[5].legend(h,[x.replace(', ',',\n',1) for x in l],loc='upper center',bbox_to_anchor=(.45,.95),labelspacing=.9,**box)
else: fig.legend(h,l,loc='lower center',bbox_to_anchor=(.5,.13),ncol=2,**box)
fig.text(.5,.012,('Reference (a)-(d): This pull request with RI_AO_RATIO 8 and 30 grid points per orbital; (e): Hartree-Fock with four-center integrals.' if mol
         else 'Reference: This pull request with the largest RI_AO_RATIO (10, 8 or 6) that finished. Systems and grids: RI-RS benchmark set.')+'\nBefore: CP2K master with the pull requests 7514, 7484 and 7321.',ha='center',va='bottom',fontsize=8)
fig.tight_layout(rect=(0,.07 if mol else .26,1,1)); fig.savefig(sys.argv[2],dpi=170)
