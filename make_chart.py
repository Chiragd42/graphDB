"""Recreate the insertion comparison from Su et al. (2025), Table 7.
Measurements are millions of inserted edges/second, 32 threads.
No new measurements are claimed.
"""
import matplotlib.pyplot as plt
import numpy as np

systems=['AdjLst','LiveGraph','Aspen','Teseo','Sortledton']
measurements={'LiveJournal (lj)':[2.43,3.02,0.20,3.40,3.45],
              'Graph500 (g5)':[0.26,1.24,0.32,3.17,3.23]}
fig, axes = plt.subplots(1, 2, figsize=(8.2, 2.75), sharex=True, sharey=True)
fig.subplots_adjust(left=.12, right=.995, bottom=.20, top=.87, wspace=.34)
y=np.arange(5)
for ax,(ds, vals) in zip(axes,measurements.items()):
    shades=['#bababa','#8f8f8f','#e2e2e2','#616161','#353535']
    bars=ax.barh(y, vals,height=.58,color=shades,edgecolor='#444444',linewidth=.55)
    ax.invert_yaxis()
    ax.set_yticks(y,systems,fontsize=11.5)
    ax.set_xlim(0,4.25)
    ax.set_xticks([0,1,2,3,4])
    ax.tick_params(axis='x',labelsize=10.5,length=2)
    ax.tick_params(axis='y',length=0,pad=5)
    ax.set_title(ds,fontsize=12.5,fontweight='bold',pad=9)
    ax.grid(axis='x',alpha=.24,linewidth=.55)
    ax.set_axisbelow(True)
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['left','bottom']].set_color('#777777')
    for bar,val in zip(bars,vals):
        ax.text(val+.07,bar.get_y()+bar.get_height()/2,f'{val:.2f}',ha='left',va='center',fontsize=10.8)
fig.supxlabel('Insertion throughput (million edges/s)',fontsize=12.0,y=.03)
fig.savefig('/mnt/data/graph_revised_34_clean/reported_inserts.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('/mnt/data/graph_revised_34_clean/reported_inserts.png',dpi=190,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
