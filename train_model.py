import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score 
import joblib

df = pd.read_csv("cleaned_youtube_data.csv")
df.columns = df.columns.str.lower().str.replace(" ", "_").str.replace("-", "_")
print(df.columns)

df = df.sort_values(by='video_publish_time') # sort by publish time, sorts videos in chronological order 
df['subscriber_gain'] = df['subscribers'].diff() #calculates how many subscribers were gained after the video


df = df.dropna()
df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna()

X = df[['views', 'watch_time_(hours)', 'impressions', 'impressions_click_through_rate_(%)']] #defining features and target
y = df['subscriber_gain']

#train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#train random forest  model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

#predictions
y_pred = model.predict(X_test)

#evaluate model
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

#save model
joblib.dump(model, "youtube_growth_model.pkl")

print("model saved successfully!")