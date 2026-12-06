# Create music_dummies
music_dummies = pd.get_dummies(music_df["genre"])

# Print the new DataFrame's shape
print("Shape of music_dummies: {}".format(drop_first=1))