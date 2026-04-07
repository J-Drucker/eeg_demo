# Put this Python script in the same folder as your .ELC file(s) and run it using:
# python elc2csv.py


import os
import pandas as pd
import re

# Loop through all electrode coordinate files
for filename in (x for x in os.listdir() if x[-4:]=='.elc'):
    print(f"Converting {filename} to CSV")
    # Open the file
    with open(filename) as f:
        # Extract the number of channels from the first line
        n_channels = int(re.search(r'\d+',f.readline())[0])
        # Loop through the rest of the lines, only if the line is the coordinates for a channel, building a list of Serieses
        coords_list = []
        for line in (x for x in f.readlines() if ':' in x):
            # Parse the line with the coordinates
            coord = re.sub('[ |\n]','',line).split(':')
            # Create a Series
            coords_list.append(
                pd.Series(                    
                    [float(x) for x in coord[1].split('\t') if not x==''], # The coordinates in mm
                    name=re.sub('\t','',coord[0]), # the channel label
                    index=['y','x','z'], # the axes (x,y,z) which are for some reason out of order
                ))
        # Put all the Serieses together into one DataFrame
        df = pd.concat(coords_list, axis=1).T
        # The indices are channel names
        df = df.rename_axis(index='channel').rename_axis(columns='axis')
        # Round to 2 decimal places to get rid of any rounding weirdness. 10um is way too precise anyway
        df = df.map(lambda x: round(x, 2))
        # Rearrange to (x,y,z) = (LR, PA, IS)
        df = df[['x','y','z']]
        # X is actually RL for some reason. Flip it
        df['x'] = -df['x']
        # We're going to save to a CSV
        new_filename = os.path.splitext(filename)[0] + '.csv'
        df.to_csv(new_filename)
        # Print a message
        if df.shape[0]==n_channels:
            print(f"File contains {df.shape[0]} coordinate positions as expected")
        else:
            print(f"FIle header specifies {n_channels} channels, but provides coordinates for {df.shape[0]} positions")