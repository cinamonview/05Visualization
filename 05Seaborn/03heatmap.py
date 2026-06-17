import matplotlib.pyplot as plt
import seaborn as sns

titanic = sns.load_dataset('titanic')

sns.set_style('darkgrid')

table = titanic.pivot_table(index=['sex'],columns=['class'], aggfunc=['size'])

sns.heatmap(table,annot=True, fmt='d', cmap='YlGnBu',linewidth=.5, cbar=False)

plt.show()

'''
컬러맵 참조 : https://matplotlib.org/stable/users/explain/colors/colormaps.html

['Greys', 'Purples', 'Blues', 'Greens', 'Oranges', 'Reds',
'YlOrBr', 'YlOrRd', 'OrRd', 'PuRd', 'RdPu', 'BuPu',
'GnBu', 'PuBu', 'YlGnBu', 'PuBuGn', 'BuGn', 'YlGn']


'''
