import pandas as pd

# Load dataset
df = pd.read_csv("cleaned_youtube_data.csv")

print("Dataset loaded successfully.\n")

# Create subscriber change column
df['subscriber_change'] = df['subscribers'].diff()

print("Subscriber change calculated.\n")

# Remove NaN values
df = df.dropna()

print("Cleaned dataset:\n")
print(df.head())

# Extract posting hour
df['video_publish_time'] = pd.to_datetime(df['video_publish_time'])
df['posting_hour'] = df['video_publish_time'].dt.hour

print("\nPosting hour extracted:\n")
print(df[['video_publish_time', 'posting_hour']].head(10))

# Create length buckets
df['length_bucket'] = pd.cut(
    df['duration'],
    bins=[0, 20, 40, 60, 120],
    labels=["0-20s", "20-40s", "40-60s", "60-120s"]
)

print("\nLength buckets created:\n")
print(df[['duration', 'length_bucket']].head())

# Calculate average subscriber growth per length bucket
length_performance = df.groupby('length_bucket')['subscriber_change'].mean()

print("\nAverage Growth Per Length Bucket:\n")
print(length_performance)

import joblib

# Load trained model
model = joblib.load("youtube_growth_model.pkl")   

print("\nModel loaded successfully.")

# Extract feature importance
feature_importance = pd.DataFrame({
    'Feature': model.feature_names_in_,
    'Importance': model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by='Importance',
    ascending=False
)

print("\nFeature Impact Ranking:\n")
print(feature_importance)

# Calculate percentile thresholds
low_threshold = df['subscriber_change'].quantile(0.25)
high_threshold = df['subscriber_change'].quantile(0.75)

print("\nGrowth Thresholds:")
print("Low Threshold (25%):", low_threshold)
print("High Threshold (75%):", high_threshold)

# Growth scoring function
def growth_score(change):
    if change >= high_threshold:
        return "High Growth Potential"
    elif change <= low_threshold:
        return "Low Growth"
    else:
        return "Moderate Growth"

# Apply scoring
df['growth_category'] = df['subscriber_change'].apply(growth_score)

print("\nGrowth Categories Assigned:\n")
print(df[['video_title','subscriber_change', 'growth_category']].head())



