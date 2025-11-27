import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

df = pd.read_csv('../accident_100k.csv')

# only need these 4 states
states = ['CA', 'FL', 'TX', 'NY']
df = df[df['State'].isin(states)]
print(f"got {len(df)} rows for {states}")

# check what's missing
print(f"missing timestamps: {df['Weather_Timestamp'].isna().sum()}")
print(f"missing severity: {df['Severity'].isna().sum()}")

# drop rows without timestamps, we need dates for task 1
# assignment says handle missing data but i'll just drop the ones without timestamps
df = df.dropna(subset=['Weather_Timestamp'])

# make plots folder
if not os.path.exists('../plots'):
    os.makedirs('../plots')


# TASK 1 - time series
print("\ntask 1...")

# convert to datetime like assignment says
df['Date'] = pd.to_datetime(df['Weather_Timestamp']).dt.date

# count accidents per day per state
daily_counts = df.groupby(['State', 'Date']).size(
).reset_index(name='Accident_Count')

# plotting
plt.figure(figsize=(14, 8))
for state in states:
    state_data = daily_counts[daily_counts['State'] == state]
    plt.plot(state_data['Date'], state_data['Accident_Count'],
             label=state, linewidth=1.5, marker='o', markersize=2, alpha=0.7)

plt.xlabel('Date')
plt.ylabel('Daily Accident Count')
plt.title('Daily Accident Counts by State', fontweight='bold')
plt.legend(title='State')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../plots/task1_timeseries.png', dpi=300, bbox_inches='tight')
plt.close()
print("done with task 1")


# TASK 2 - heatmap day of week
print("\ntask 2...")

# get day of week from timestamp
df['DayOfWeek'] = pd.to_datetime(df['Weather_Timestamp']).dt.day_name()

# count by state and day
day_counts = df.groupby(['State', 'DayOfWeek']
                        ).size().reset_index(name='Count')

# normalize per state so proportions are comparable
# they want normalized frequency
heatmap_data = []
for state in states:
    state_data = day_counts[day_counts['State'] == state].copy()
    total = state_data['Count'].sum()
    state_data['Normalized'] = state_data['Count'] / total if total > 0 else 0
    heatmap_data.append(state_data)

heatmap_df = pd.concat(heatmap_data)

# make it a matrix for the heatmap
heatmap_matrix = heatmap_df.pivot(
    index='DayOfWeek', columns='State', values='Normalized')

# fix the day order so it's monday to sunday
day_order = ['Monday', 'Tuesday', 'Wednesday',
             'Thursday', 'Friday', 'Saturday', 'Sunday']
heatmap_matrix = heatmap_matrix.reindex(day_order)

# plot heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(heatmap_matrix, annot=True, fmt='.3f', cmap='YlOrRd',
            cbar_kws={'label': 'Normalized Frequency'}, linewidths=0.5)
plt.xlabel('State')
plt.ylabel('Day of Week')
plt.title('Accident Density by Day-of-Week and State', fontweight='bold')
plt.tight_layout()
plt.savefig('../plots/task2_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("done with task 2")


# TASK 3 - severity vs weather
print("\ntask 3...")

# only these weather types from assignment
weather_filter = ['Fair', 'Mostly Cloudy', 'Cloudy', 'Clear']
df_weather = df[df['Weather_Condition'].isin(weather_filter)].copy()

# 2x2 subplots - one per state
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
axes = axes.flatten()

# boxplot for each state showing severity by weather
for idx, state in enumerate(states):
    state_data = df_weather[df_weather['State'] == state]

    box_data = []
    weather_types = []
    for weather in weather_filter:
        weather_severity = state_data[state_data['Weather_Condition']
                                      == weather]['Severity'].dropna()
        if len(weather_severity) > 0:
            box_data.append(weather_severity.values)
            weather_types.append(weather)

    if box_data:
        bp = axes[idx].boxplot(box_data, patch_artist=True)
        axes[idx].set_xticklabels(weather_types)

        # make it colorful
        colors = ['lightblue', 'lightgreen', 'lightyellow', 'lightcoral']
        for patch, color in zip(bp['boxes'], colors[:len(bp['boxes'])]):
            patch.set_facecolor(color)

    axes[idx].set_xlabel('Weather Condition')
    axes[idx].set_ylabel('Severity')
    axes[idx].set_title(f'Accident Severity in {state}', fontweight='bold')
    axes[idx].grid(True, alpha=0.3)

plt.suptitle('Accident Severity vs Weather Category by State',
             fontweight='bold')
plt.tight_layout()
plt.savefig('../plots/task3_weather.png', dpi=300, bbox_inches='tight')
plt.close()
print("done with task 3")


# TASK 4 - severity histogram
print("\ntask 4...")

# 2x2 subplots again
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
axes = axes.flatten()


bin_range = range(1, 6)  # severity goes from 1 to 4
x_limits = (0.5, 4.5)

# histogram for each state
for idx, state in enumerate(states):
    state_data = df[df['State'] == state]['Severity'].dropna()

    axes[idx].hist(state_data, bins=bin_range,
                   edgecolor='black', alpha=0.7, color='steelblue')
    axes[idx].set_xlabel('Severity')
    axes[idx].set_ylabel('Frequency')
    axes[idx].set_title(
        f'Accident Severity Distribution in {state}', fontweight='bold')
    axes[idx].set_xlim(x_limits)
    axes[idx].set_xticks([1, 2, 3, 4])
    axes[idx].grid(True, alpha=0.3, axis='y')

plt.suptitle('Accident Severity Distribution by State', fontweight='bold')
plt.tight_layout()
plt.savefig('../plots/task4_histograms.png', dpi=300, bbox_inches='tight')
plt.close()
print("done with task 4")


# TASK 5
print("\ntask 5...")

print("question: does lower visibility = higher severity?")

# clean data - drop missing values
explore_df = df[['State', 'Severity', 'Visibility(mi)']].dropna()

# scatter plot with trend line to see relationship
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
axes = axes.flatten()

for idx, state in enumerate(states):
    state_data = explore_df[explore_df['State'] == state]

    axes[idx].scatter(state_data['Visibility(mi)'], state_data['Severity'],
                      alpha=0.5, s=20, color='darkblue')

    # add trend line if we have data
    if len(state_data) > 1:
        z = np.polyfit(state_data['Visibility(mi)'], state_data['Severity'], 1)
        p = np.poly1d(z)
        x_line = np.linspace(state_data['Visibility(mi)'].min(),
                             state_data['Visibility(mi)'].max(), 100)
        axes[idx].plot(x_line, p(x_line), "r--", linewidth=2, label='Trend')
        axes[idx].legend()

    axes[idx].set_xlabel('Visibility (miles)')
    axes[idx].set_ylabel('Severity')
    axes[idx].set_title(
        f'Visibility vs Severity in {state}', fontweight='bold')
    axes[idx].grid(True, alpha=0.3)

plt.suptitle('Visibility vs Accident Severity by State', fontweight='bold')
plt.tight_layout()
plt.savefig('../plots/task5_exploration.png', dpi=300, bbox_inches='tight')
plt.close()
print("done with task 5")

# conclusion for task 5
print("\nConclusion:")
print("Looking at the scatter plots, there doesn't seem to be a strong relationship")
print("between visibility and severity in most states. The trend lines are pretty flat,")
print("which suggests visibility alone might not be a major factor. Other things like")
print("driver behavior or road conditions probably matter more.")

print("\nall done! check plots/ folder")
