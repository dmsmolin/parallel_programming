import matplotlib.pyplot as plt

threads_block   = [2, 3, 4, 5, 6, 7, 8]
speedup_block   = [2.00, 1.65, 2.46, 2.50, 3.28, 3.44, 4.08]

threads_cyclic  = [2, 3, 4, 5, 6, 7, 8, 16]
speedup_cyclic  = [2.00, 2.99, 3.99, 4.98, 5.96, 6.93, 7.92, 14.16]

plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 13

fig, ax1 = plt.subplots()

ax1.plot(threads_block, speedup_block, 'o-', color='tab:red',
         linewidth=2, markersize=8, label='Блочное распределение')
ax1.plot(threads_block, threads_block, 'k--', linewidth=2, label='Идеал')

ax1.set_xticks([1, 2, 3, 4, 5, 6, 7, 8])
ax1.set_xticklabels(['1', '2', '3', '4', '5', '6', '7', '8'])
ax1.set_xlabel('Число потоков', fontsize=13)
ax1.set_ylabel('Ускорение', fontsize=13)
ax1.set_title('Ускорение при блочном распределении', fontsize=14)
ax1.grid(True, which='both', linestyle='--', alpha=0.6)
ax1.legend(fontsize=11)

for x, y in zip(threads_block, speedup_block):
    ax1.annotate(f'{y:.2f}×', (x, y), textcoords='offset points',
                 xytext=(0, 8), ha='center', fontsize=9)

fig.tight_layout()
fig.savefig('speedup_view1_block.png', dpi=150)
plt.show()

fig, ax2 = plt.subplots()

ax2.plot(threads_cyclic, speedup_cyclic, 'o-', color='tab:blue',
         linewidth=2, markersize=8, label='Циклическое распределение')
ax2.plot(threads_cyclic, threads_cyclic, 'k--', linewidth=2, label='Идеал')

ax2.set_xticks([1, 2, 3, 4, 5, 6, 7, 8, 16])
ax2.set_xticklabels(['1', '2', '3', '4', '5', '6', '7', '8', '16'])
ax2.set_xlabel('Число потоков', fontsize=13)
ax2.set_ylabel('Ускорение', fontsize=13)
ax2.set_title('Ускорение при циклическом распределении', fontsize=14)
ax2.grid(True, which='both', linestyle='--', alpha=0.6)
ax2.legend(fontsize=11)

for x, y in zip(threads_cyclic, speedup_cyclic):
    ax2.annotate(f'{y:.2f}×', (x, y), textcoords='offset points',
                 xytext=(0, 8), ha='center', fontsize=9)

fig.tight_layout()
fig.savefig('speedup_view1_cyclic.png', dpi=150)
plt.show()