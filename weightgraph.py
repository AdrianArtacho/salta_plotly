import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main(gen_filename):
    print("Reading parameters from", 'OUTPUT/'+ gen_filename+"/"+gen_filename + '_json.json', "...")
    with open('OUTPUT/'+gen_filename+"/"+gen_filename + '_json.json', 'r') as f:
        input_json = json.load(f)

    list_features = []
    list_df = []
    for feature_name in input_json['featuredict'].keys():
        list_features.append(feature_name)
        list_df.append([feature_name, input_json['featuredict'][feature_name]['weight']])

    print("Unique features:", len(list_features))
  
    # Create the pandas DataFrame
    df_weights = pd.DataFrame(list_df, columns=['feature_name', 'weight_value'])
    # print(df_weights)

    weightfile_path = 'OUTPUT/'+gen_filename+'/weights.csv'
    df_weights_sorted = df_weights.sort_values(by='weight_value', ascending=False)
    print(df_weights)

    df_weights_sorted.to_csv(weightfile_path, index=False)
    print("weights saved onto", weightfile_path)


    # set color palette, lower and max values 
    pal = list(sns.color_palette(palette='viridis', n_colors=len(list_features)).as_hex())
    lowerLimit = 0
    # max_v = 1.

    def radial_plot(input_df, column_name, title):
        input_df.reset_index(inplace=True, drop=True)
        plt.figure(figsize=(12,12))
        ax = plt.subplot(111, polar=True)
        plt.axis()
        
        heights = input_df[column_name]
        width = 2*np.pi / len(input_df.index)

        indexes = list(range(1, len(input_df.index)+1))
        angles = [element * width for element in indexes]

        bars = ax.bar(x=angles, height=heights, width=width, bottom=lowerLimit,
                    linewidth=1, edgecolor="white", color=pal)
        
        labelPadding = 2

        for bar, angle, height, label in zip(bars, angles, heights, list_features):
            rotation = np.rad2deg(angle)
            alignment = ""
        
            if angle >= np.pi/2 and angle < 3*np.pi/2:
                alignment = "right"
                rotation = rotation + 180
            else: 
                alignment = "left"

            ax.text(x=angle, y=lowerLimit + bar.get_height() + labelPadding,
                    s=label, ha=alignment, va='center', rotation=rotation, 
                    rotation_mode="anchor")
        
            ax.set_thetagrids([], labels=[])
            plt.title(title)
        return ax

    ## Apply the function
    radial_plot(df_weights, 'weight_value', 'weights!')
    plt.savefig('OUTPUT/' + str(gen_filename)+"/"+str(gen_filename) + '-weights.png')

if __name__ == "__main__":
    main()