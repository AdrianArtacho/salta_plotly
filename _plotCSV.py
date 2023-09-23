import pandas as pd
import matplotlib.pyplot as plt

headers = ['x_axis']
df = pd.read_csv('OUTPUT/test-7f.csv', names=headers)
df['x_axis'] = df['x_axis'].astype(float)
df['y_axis'] = df['y_axis'].astype(float)

df.plot()
plt.show()
