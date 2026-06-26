# Simple K-Means Clustering

from sklearn.cluster import KMeans
import pandas as pd
import matplotlib.pyplot as plt

# Student Marks
marks = [35, 40, 45, 50, 75, 80, 85, 90]

# Create DataFrame
df = pd.DataFrame({'Marks': marks})

# Apply K-Means
model = KMeans(n_clusters=2)

# Create Clusters
df['Cluster'] = model.fit_predict(df)

# Print Output
print(df)

# Plot Graph
plt.scatter(df['Marks'], df['Cluster'])

plt.xlabel("Marks")
plt.ylabel("Cluster")
plt.title("Student Clustering")

plt.show()
