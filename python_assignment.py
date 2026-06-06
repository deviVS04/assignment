

import pandas as pd
import numpy as np


df = pd.read_csv('employee.csv')


np.random.seed(42)  # For reproducibility
df['Height'] = np.random.randint(150, 181, size=len(df))

team_distribution = df['Team'].value_counts()
team_percentage = (team_distribution / len(df)) * 100

team_summary = pd.DataFrame({
    'Employee Count': team_distribution,
    'Percentage (%)': team_percentage.round(2)
})


position_distribution = df['Position'].value_counts()

bins = [18, 25, 30, 35, 40, 45, 50]
labels = ['18-25', '26-30', '31-35', '36-40', '41-45', '46-50']

df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)


age_group_counts = df['Age_Group'].value_counts().sort_index()

print(age_group_counts)


team_salary = df.groupby('Team')['Salary'].sum().sort_values(ascending=False)

print(team_salary)


highest_team = team_salary.idxmax()
highest_team_salary = team_salary.max()

# Correlation between Age and Salary
correlation = df['Age'].corr(df['Salary'])

print(f"Correlation between Age and Salary: {correlation:.3f}")

import matplotlib.pyplot as plt

plt.figure(figsize=(8,6))
plt.scatter(df['Age'], df['Salary'])

plt.title('Age vs Salary')
plt.xlabel('Age')
plt.ylabel('Salary')
plt.show()

#Bar
df['Team'].value_counts().plot(kind='bar')
plt.title('Employees in Each Team')
plt.xlabel('Team')
plt.ylabel('Count')
plt.show()

#pie
df['Position'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title('Employees by Position')
plt.ylabel('')
plt.show()

bins = [18,25,30,35,40,45,50]
labels = ['18-25','26-30','31-35','36-40','41-45','46-50']

df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)

df['Age_Group'].value_counts().sort_index().plot(kind='bar')
plt.title('Age Group Distribution')
plt.xlabel('Age Group')
plt.ylabel('Count')
plt.show()

df.groupby('Team')['Salary'].sum().plot(kind='bar')
plt.title('Salary Expenditure by Team')
plt.show()


plt.scatter(df['Age'], df['Salary'])
plt.title('Age vs Salary')
plt.xlabel('Age')
plt.ylabel('Salary')
plt.show()


