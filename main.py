import pandas as pd
import matplotlib.pyplot as plt

# Make a simple dataset (no file needed!)
data = {
    "Group": ["Children", "Adults", "Elderly"],
    "Survival": [40, 80, 20],
    "Total": [50, 200, 60]
}

df = pd.DataFrame(data)

# Calculate mean survival rate
df['Mean_Survival'] = df['Survival'] / df['Total']

# Plot
df.plot(x='Group', y='Mean_Survival', kind='bar', color="blue",)

plt.title('Average Survival Rate (Example Data)')
plt.ylabel('Mean Survival (0 to 1)')
plt.xlabel('Passenger Group')
plt.ylim(0, 1)
plt.show()