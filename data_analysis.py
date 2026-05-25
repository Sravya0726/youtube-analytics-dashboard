import pandas as pd

df = pd.read_csv("youtube_channel_data.csv")

#create uploads count
df["uploads"] = len(df)

print("\nColumns:")
print(df.columns)

print("\nMissing values:")
print(df.isnull().sum())

print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())

#cleaning
df.columns = df.columns.str.strip()
df.drop_duplicates(inplace=True)

df.to_csv("cleaned_youtube_data.csv", index=False)
print("cleaning completed!")

# feature engineering process
# Engagement Rate
print("Column Names:")
print(df.columns)
# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("Cleaned Column Names:")
print(df.columns)

# 1️⃣ Views per Upload
df["views_per_upload"] = df["views"] / df["uploads"]

# 3️⃣ Views per Subscriber
df["views_per_subscriber"] = df["views"] / df["subscribers"]

# 4️⃣ Channel Performance Score
if "subscribers" not in df.columns: df['subscribers'] = 0 # handle missing subsscribers
df["performance_score"] = (
    df["subscribers"] * 0.4 +
    df["views"] * 0.4 +
    df["uploads"] * 0.2
)

print(df[[
    "views_per_upload",
    "views_per_subscriber",
    "performance_score"
]].head())

#print("Top 5 Channels by Subscribers:")
#print(df.sort_values(by="subscribers", ascending=False).head())

#print("\nTop 5 Channels by Performance Score:")
#print(df.sort_values(by="performance_score", ascending=False).head())

print("\n--- LOADING YOUTUBE CHANNEL DATA ---")


# Clean dataset
df = df.dropna(subset=["video_title"])

# Convert numeric columns safely
df["views"] = pd.to_numeric(df["views"], errors="coerce")
df["watch_time_hours)"] = pd.to_numeric(df["watch_time_(hours)"], errors="coerce")
df["subscribers"] = pd.to_numeric(df["subscribers"], errors="coerce")

print("\nDataset loaded and cleaned successfully!")

# ---------------- ANALYSIS ----------------

print("\nMost viewed video:")
most_viewed = df.sort_values(by="views", ascending=False)[
    ["video_title", "views"]
].head(1)

print(most_viewed)

print("\nTop 5 Most Viewed Videos:")
top_videos = df.sort_values(by="views", ascending=False)[
    ["video_title", "views"]
].head(5)

print(top_videos)
print("\nTop 5 Videos by Watch Time:")
top_watchtime = df.sort_values(
    by="watch_time_(hours)", ascending=False
)[["video_title", "watch_time_(hours)"]].head(5)

print(top_watchtime)

print("\nTop Videos by subscriber Gain:")
top_subs = df.sort_values(
    by="subscribers", ascending=False
)[["video_title", "subscribers"]].head(5)

print(top_subs)

print("\nChannel Summary:")

print("Total views:", df["views"].sum())
print("Total Watch Time:", df["watch_time_(hours)"].sum())
print("Total subscribers Gained:", df["subscribers"].sum())
print("Total Videos:", df.shape[0])

# Normalize columns (scale between 0 and 1)
df["views_norm"] = df["views"] / df["views"].max()
df["Watch_norm"] = df["watch_time_(hours)"] / df["watch_time_(hours)"].max()
df["Subs_norm"] = df["subscribers"] / df["subscribers"].max()

df["Performance_score"] = (
    0.5 * df["views_norm"] +
    0.3 * df["Watch_norm"] +
    0.2 * df["Subs_norm"]
)

print("\nTop 5 Overall Performing Videos:")

top_performance = df.sort_values(
    by="Performance_score", ascending=False
)[["video_title", "Performance_score"]].head(5)

print(top_performance)

# Calculate average subscribers gained
avg_subs = df["subscribers"].mean()

print("\nAverage subscribers per Video:", avg_subs)

# High growth videos
high_growth = df[df["subscribers"] > avg_subs]

print("\nHigh Growth Videos:")
print(high_growth[["video_title", "subscribers"]].sort_values(
    by="subscribers", ascending=False
))

df["Growth_efficiency"] = (
    df["subscribers"] / df["views"]
)

print("\nTop Videos by Growth Efficiency:")
print(df.sort_values(
    by="Growth_efficiency", ascending=False
)[["video_title", "Growth_efficiency"]].head(5))

avg_performance = df["Performance_score"].mean()

df["Growth"] = df["Performance_score"].apply(
    lambda x: "High Growth Potential" if x > avg_performance else "Low Growth Potential"
)

print("\nGrowth Prediction Sample:")
print(df[["video_title", "Growth"]].head(10))

df["video_title"] = df["video_title"].fillna("Unknown Video")

print("\n--- CHANNEL GROWTH STATUS ---")

df['subscriber_change'] = df['subscribers'].diff()

latest_change = df['subscriber_change'].iloc[-1]

if latest_change > 0:
    status = "channel is growing"
elif latest_change == 0:
    status = "channel is stable"
else:
    status = "channle is declining"
    print(status)

import matplotlib.pyplot as plt

import matplotlib.pyplot as plt
import pandas as pd

# ---------- BAR CHART ----------
top_videos = df.sort_values("views", ascending=False).head(5)

plt.figure()
plt.bar(top_videos["video_title"], top_videos["views"])
plt.title("Top 5 Videos by views")
plt.xlabel("video_title")
plt.ylabel("views")
plt.xticks(rotation=45)

# ---------- LINE CHART ----------
df["video_publish_time"] = pd.to_datetime(
    df["video_publish_time"], errors="coerce"
)

timeline = df.sort_values("video_publish_time")

plt.figure()
plt.plot(timeline["video_publish_time"], timeline["views"])
plt.title("views Over Time")
plt.xlabel("Upload Date")
plt.ylabel("views")

# Show ALL charts together
plt.figure(1)
plt.savefig("top_videos_bar_chart.png")

plt.figure(2)
plt.savefig("views_timeline_chart.png")

plt.show()

df.to_csv("cleaned_youtube_data.csv", index=False)
print("cleaned dataset with growth saved")


