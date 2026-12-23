import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('resume_dataset_200k_enhanced.csv')

## 1
df1 = df.groupby('education_level', as_index=False).agg({
    'cgpa': 'mean',
    'skills_score': 'mean',
    'experience_years': 'max'
}).round(2)



## 2
df2 = df.groupby('company_type', as_index=False).agg({
    'hired': 'sum'
}).sort_values(by='hired', ascending=False)



## 3
df3 = df.groupby('university_tier', as_index=False).agg({
    'projects': 'mean',
    'internships': 'mean',
    'skills_score': 'mean'
}).round(2)



## 4
df4 = df.groupby(['education_level', 'company_type'], as_index=False).agg({
    'cgpa': 'mean'
}).sort_values(by=['education_level', 'company_type', 'cgpa'], ascending=False)



## 5
df5 = pd.DataFrame()
df5['max'] = df['experience_years'].max()
df5['min'] = df['experience_years'].min()
df5['median'] = df['experience_years'].median()
df5['mean'] = df['experience_years'].mean()



## 6
df6 = df[['candidate_id', 'skills_score']].sort_values(by='skills_score', ascending=False)
df6['rank'] = df6['skills_score'].rank(method='dense', ascending=False)
df6[df6['rank'] <= 10]



## 7
df['skill_type'] = df['skills_score'].map(lambda x: 'High skill' if x >= 35 else( 'Medium' if x >= 25 else 'Low'))



## 8
df8 = df.groupby('education_level', as_index=False).agg({
    'hired': 'sum'
}).sort_values(by='hired', ascending=False).head(1)



## 9
df9 = df.groupby('company_type', as_index=False).agg({
    'skills_score': 'mean'
}).sort_values(by='skills_score', ascending=False).head(1)



## 10
df10 = df[df['experience_years'] <= 3]
df10['exp'] = '<3'
df10 = df10.groupby('exp').agg({
    'hired': 'mean'
}).round(2)
df10['hired'] * 100
pd.DataFrame(df10)



df11 = df[(df['experience_years'] > 3) & (df['experience_years'] <= 5)]
df11['exp'] = '3 < 5'
df11 = df11.groupby('exp').agg({
    'hired': 'mean'
}).round(2)
df11['hired'] * 100
pd.DataFrame(df11)



df12 = df[df['experience_years'] > 5]
df12['exp'] = '> 5'
df12 = df12.groupby('exp').agg({
    'hired': 'mean'
}).round(2)
df12['hired'] * 100
pd.DataFrame(df12)



## 11
df13 = df.groupby('hired', as_index=False).agg({
    'experience_years': 'mean'
}).round(2)



## 12
df['exp_rank'] = df.groupby('company_type', as_index=False)['experience_years'].rank(method='dense', ascending=False)
df[df['exp_rank'] == 1]



## 13
df14 = df.groupby('university_tier', as_index=False).agg({
    'hired': 'sum'
}).sort_values(by='hired', ascending=False)

plt.figure(figsize=(10,6))
plt.plot(df14['university_tier'], df14['hired'], 
         marker='o', linestyle='-', color='royalblue', linewidth=2)
plt.fill_between(df14['university_tier'], df14['hired'], 
                 color='lightblue', alpha=0.4)
plt.xlabel("universities")
plt.ylabel("students got hired")
plt.title("which tire unis got the most hired graduates ")
for x, y in zip(df14['university_tier'], df14['hired']):
    plt.text(x, y + 1, f"{y:.2f}", ha='center')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()










df15 = df.groupby('company_type', as_index=False).agg({
    'hired': 'sum'
}).sort_values(by='hired', ascending=False)

plt.figure(figsize=(15,4))
bars = plt.barh(df15['company_type'], 
                df15['hired'], 
                color='mediumseagreen')
plt.xlabel("Hired")
plt.ylabel("Company Type")
plt.title("Which company Type is hiring most employees")
for bar, value in zip(bars, df15['hired']):
    plt.text(value + 50000, bar.get_y() + bar.get_height()/2,
             f"{value:,.0f}", va='center')
plt.gca().invert_yaxis()
plt.tight_layout()  
plt.show()
