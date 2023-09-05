import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker
import plotly.graph_objects as go

df_ridge = pd.read_csv('t12-mwe.csv')
print("max value:", df_ridge['values'].max())
print("min value:", df_ridge['values'].min())

#change color scale for each feature
list_features = list(set(df_ridge['feature']))
pal = list(sns.color_palette(palette='viridis', n_colors=len(list_features)).as_hex())


def kde_ridge(df_input, values_col, features_col, title):
    sns.set_theme(style="white", rc={"axes.facecolor": (0, 0, 0, 0)})

    # Initialize the FacetGrid object
    g = sns.FacetGrid(df_input, row= features_col, hue=features_col, aspect=15, height=0.65, palette=pal)

    # Draw the densities in a few steps
    g.map(sns.kdeplot, values_col,
          bw_adjust=.5, clip_on=False,fill=True, alpha=1, linewidth=1.5)

    g.map(sns.kdeplot, values_col, clip_on=False, color="w", lw=2, bw_adjust=.5)

    # passing color=None to refline() uses the hue mapping
    g.map(plt.axhline, y=0, linewidth=2, linestyle="-", color=None, clip_on=False)
    
    def label(x, color, label):
        ax = plt.gca()
        ax.text(0, .2, label, fontweight="bold", color=color,ha="left", va="center", transform=ax.transAxes)
    
    g.map(label, features_col)

    # Set the subplots to overlap
    g.fig.subplots_adjust(hspace=-.25)

    # Remove axes details that don't play well with overlap
    g.set_titles("")
    g.set(yticks=[], ylabel="", xlabel= title)
    g.despine(bottom=True, left=True)

    return g

    
kde_ridge(df_ridge, 'values', 'feature', "Awesome Title")
plt.savefig('t12-mwe' + '.png')
plt.show()
