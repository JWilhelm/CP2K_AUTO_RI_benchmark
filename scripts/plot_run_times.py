# Wall time of every calculation of the RI-RS benchmark set: this pull request against the version before
# usage: plot_run_times.py run_times.csv figure.png
import csv,sys,statistics as st
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':['Liberation Sans','DejaVu Sans'],'font.size':9})
T={(r['calculation'],r['version'],r['RI_AO_RATIO']):float(r['wall time (s)']) for r in csv.DictReader(open(sys.argv[1]))}
S=sorted({k[0] for k in T}); N='This pull request'; M='before'
G=[('Hartree-Fock',('HSE06','PBE0','wB97','TDDFT'),'#0060b0','o'),('RPA',('RPA',),'#e07b00','s'),('$GW$, BSE',('GW','ev','COH','RTBSE'),'#1a8a3a','^')]
fig,ax=plt.subplots(1,2,figsize=(7.2,4.2),sharex=True,sharey=True)
for a,(new,old,name) in zip(ax,(('3','3','(a) Same RI_AO_RATIO'),('2.5','3','(b) Smaller RI_AO_RATIO'))):
    q=[]
    for l,p,c,m in G:
        xy=[(T[s,M,old],T[s,N,new]) for s in S if s.startswith(p) and (s,M,old) in T and (s,N,new) in T]; q+=[y/x for x,y in xy]
        if xy: a.plot(*zip(*xy),ls='',marker=m,ms=5,color=c,label=l,mec='white',mew=.4)
    a.plot([10,20000],[10,20000],color='black',lw=1); a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(20,10000); a.set_ylim(20,10000)
    a.grid(True,color='0.85',lw=.5); a.grid(True,which='minor',color='0.93',lw=.4); a.set_axisbelow(True); a.set_title(name,loc='left',fontsize=9)
    a.set_xlabel('Before, RI_AO_RATIO %s: wall time (s)'%old); a.set_ylabel('This pull request, RI_AO_RATIO %s:\nwall time (s)'%new)
    a.tick_params(labelleft=True); [x.set_major_formatter('{x:.0f}') for x in (a.xaxis,a.yaxis)]; print(name,len(q),'median',st.median(q) if q else None,min(q or [0]),max(q or [0]),'slower',sum(x>1 for x in q))
    a.text(6500,4300,'Equal',rotation=45,ha='right',va='top',bbox=dict(facecolor='white',edgecolor='none',pad=1)); a.legend(loc='upper left',frameon=True,fancybox=False,edgecolor='black',facecolor='white',framealpha=1)
fig.text(.5,.012,'One point: one calculation of the RI-RS benchmark set (crystals, molecules, layers) on 32 cores.\nBefore: CP2K master with the pull requests 7514, 7484 and 7321.',ha='center',va='bottom',fontsize=8); fig.tight_layout(rect=(0,.07,1,1)); fig.savefig(sys.argv[2],dpi=170)
