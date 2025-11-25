import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Load Data ---
print("--- Loading Data ---")
df = pd.read_csv('music_playlist.csv')
print(df.head()) # Display first 5 rows to check data
print(f"\nTotal songs in playlist: {len(df)}\n")

# --- 2. Find Average Duration ---
avg_duration = df['Duration (Seconds)'].mean()
print(f"Average Song Duration: {avg_duration:.2f} seconds ({avg_duration/60:.2f} minutes)")

# --- 3. Find Most Common Genre ---
# value_counts() counts occurrences, idxmax() gets the top one
most_common_genre = df['Genre'].value_counts().idxmax()
genre_count = df['Genre'].value_counts().max()
print(f"Most Common Genre: {most_common_genre} ({genre_count} songs)")

# --- 4. Bar Chart: Duration per Song ---
plt.figure(figsize=(12, 6)) # Set figure size (Width, Height)
plt.bar(df['Song Name'], df['Duration (Seconds)'], color='skyblue')
plt.xlabel('Song Name')
plt.ylabel('Duration (Seconds)')
plt.title('Duration of Songs in Playlist')
plt.xticks(rotation=45, ha='right') # Rotate song names so they don't overlap
plt.tight_layout() # Adjust layout to prevent clipping
plt.show()

# --- 5. Pie Chart: Genre Distribution ---
genre_counts = df['Genre'].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(genre_counts, labels=genre_counts.index, autopct='%1.1f%%', startangle=140)
plt.title('Distribution of Genres')
plt.show()

# --- 6. Insights ---
print("\n--- Insights about my Listening Patterns ---")

# Insight 1: Genre diversity
print(f"1. Genre Diversity: My playlist features {df['Genre'].nunique()} different genres,")
print(f"   with {most_common_genre} being the most dominant genre ({(genre_count/len(df)*100):.1f}% of songs).")

# Insight 2: Song length preference
min_duration = df['Duration (Seconds)'].min()
max_duration = df['Duration (Seconds)'].max()
print(f"\n2. Song Length Preference: My favorite songs range from {min_duration} to {max_duration} seconds,")
print(f"   with an average of {avg_duration:.0f} seconds. Most of my songs are over 4 minutes,")
print(f"   showing a preference for longer, more complex compositions.")

# Insight 3: Era preference
old_songs = len(df[df['Release Year'] < 1980])
new_songs = len(df[df['Release Year'] >= 1990])
print(f"\n3. Era Preference: Out of {len(df)} songs, {old_songs} are from the 70s or earlier,")
print(f"   {new_songs} are from the 90s onward. This shows I appreciate both classic rock")
print(f"   and alternative music from the 90s-2000s era.")