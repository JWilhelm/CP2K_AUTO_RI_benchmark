# Errors of the periodic calculations against RI_AO_RATIO
# usage: plot_errors_crystals.py results.csv errors_crystals.png
import csv,sys,statistics as st
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,MultipleLocator
plt.rcParams.update({'font.family':['Liberation Sans','DejaVu Sans'],'font.size':9,'mathtext.fontset':'custom','mathtext.it':'Liberation Sans:italic','mathtext.rm':'Liberation Sans'})
R=['1.5','2','2.5','3','4']; X=[float(r) for r in R]; COLUMN={'before':'error before','This pull request':'error this pull request'}
E={}
for r in csv.DictReader(open(sys.argv[1])):
    if r['set']!='crystals': continue
    for v,c in COLUMN.items():
        try: E.setdefault((r['quantity'],r['calculation']),{})[v,r['RI_AO_RATIO']]=abs(float(r[c]))
        except ValueError: pass
E={k:e for k,e in E.items() if len(e)==10}
P=[('total energy','(a) Hartree-Fock: total energy','32 calculations:\ncrystals, liquid water','meV/atom',32),
   ('RPA correlation energy','(b) RPA: correlation energy','12 calculations: crystals,\nliquid water, cluster, polymer','meV/atom',12),
   ('band gap','(c) $GW$ or COHSEX: band gap','19 calculations:\ncrystals, layers, 1 molecule','meV',19)]
S=[(st.mean,'Mean','-','D'),(st.median,'Median',':','v')]; C={'before':('Before','0.45'),'This pull request':('This pull request','#e07b00')}
BOX=dict(frameon=True,fancybox=False,edgecolor='black',facecolor='white',framealpha=1)
def axis(a,k):
    a.set_yscale('log'); a.set_ylim(.1 if k<2 else .5,200); a.set_yticks([1,10,100]); a.yaxis.set_major_formatter(FuncFormatter(lambda y,_:'%g'%y))
    a.grid(True,color='0.85',lw=.5); a.grid(True,which='minor',color='0.93',lw=.4); a.set_axisbelow(True)
fig,ax=plt.subplots(1,3,figsize=(7.8,4.0))
for k,(q,name,what,unit,n) in enumerate(P):
    a=ax[k]; e=[E[x] for x in E if x[0]==q]; assert len(e)==n,(q,len(e))
    for v,(l,c) in C.items():
        for f,s,ls,m in S:
            y=[f([d[v,r] for d in e]) for r in R]; print(q,l,s,['%.1f'%t for t in y]); a.plot(X,y,ls=ls,marker=m,ms=5,lw=1.6,color=c,label='%s, %s'%(l,s.lower()))
    axis(a,k); a.xaxis.set_major_locator(MultipleLocator(1)); a.xaxis.set_minor_locator(MultipleLocator(.5)); a.set_xlim(1.3,4.2)
    a.set_title(name+'\n'+what+('\n' if '\n' not in what else ''),loc='left',fontsize=9); a.set_ylabel('|Error| (%s)'%unit); a.set_xlabel('RI functions per orbital\n(RI_AO_RATIO)')
h,l=ax[0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',bbox_to_anchor=(.5,.12),ncol=2,**BOX)
fig.text(.5,.012,'Reference: This pull request with the largest RI_AO_RATIO (10, 8 or 6) that finished.\nBefore: CP2K master with the pull requests 7514, 7484 and 7321.',ha='center',va='bottom',fontsize=8)
fig.tight_layout(rect=(0,.23,1,1)); fig.savefig(sys.argv[2],dpi=170)
