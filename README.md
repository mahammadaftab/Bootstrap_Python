# Bootstrap_Python

## Music Playlist Analyzer

A data analysis project for the **LetsUpgrade.in Data Science with Python** course. This application analyzes your favorite music playlist and provides insights about your listening patterns.

### Project Overview

This assignment demonstrates core data science skills including:
- Data loading and manipulation with pandas
- Statistical analysis (mean, mode, value counts)
- Data visualization with matplotlib (bar charts, pie charts)
- Pattern recognition and insights generation

### Features

✅ **Load Data**: Reads music playlist from CSV file
✅ **Average Duration**: Calculates mean song duration
✅ **Most Common Genre**: Identifies the dominant genre in your playlist
✅ **Duration Visualization**: Bar chart showing duration for each song
✅ **Genre Distribution**: Pie chart showing genre breakdown
✅ **Listening Insights**: Generates 3 personalized insights about music preferences

### Dataset Structure

The `music_playlist.csv` file contains the following columns:

| Column | Type | Description |
|--------|------|-------------|
| Song Name | String | Title of the song |
| Artist | String | Name of the artist/band |
| Duration (Seconds) | Integer | Song length in seconds |
| Genre | String | Music genre classification |
| Release Year | Integer | Year the song was released |

### Sample Data

The playlist includes 15 songs featuring:
- **Genres**: Rock, Alternative
- **Duration Range**: 175-482 seconds
- **Average Duration**: 312.53 seconds (5.21 minutes)
- **Era Range**: 1967-1997

### Requirements

- Python 3.8+
- pandas
- matplotlib

### Installation

1. Clone the repository:
```bash
git clone https://github.com/mahammadaftab/Bootstrap_Python.git
cd Bootstrap_Python/Assignment
```

2. Install required packages:
```bash
pip install pandas matplotlib
```

### Usage

Run the analyzer:
```bash
python main.py
```

### Output

The script will display:
1. First 5 rows of your playlist data
2. Total number of songs
3. Average song duration (in seconds and minutes)
4. Most common genre with count
5. Interactive bar chart of song durations
6. Interactive pie chart of genre distribution
7. Three detailed insights about your listening patterns:
   - Genre diversity analysis
   - Song length preferences
   - Era preference trends

### Example Insights Generated

1. **Genre Diversity**: Analyzes the distribution of genres in your playlist
2. **Song Length Preference**: Shows your tendency toward longer or shorter songs
3. **Era Preference**: Identifies whether you prefer classic or modern music

### File Structure

```
Bootstrap_Python/
├── README.md
└── Assignment/
    ├── main.py                 # Main analyzer script
    └── music_playlist.csv      # Your favorite songs data
```

### Author

Created for LetsUpgrade.in Data Science with Python Course

### License

MIT License