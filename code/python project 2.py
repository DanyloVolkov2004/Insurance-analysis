import os;
import numpy as np;
import matplotlib.pyplot as plt;
import pandas as pd;
import seaborn as sns;



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "datasets")
insurance_path = os.path.join(BASE_DIR,'insurance.csv')


def printhead(df):
    print(df.head())

insurances_dataset = pd.read_csv(insurance_path)


#Dataset Overview
#Step 1

insurances_dataset.head()
insurances_dataset.shape
insurances_dataset.describe()
insurances_dataset.info()

#Data Preparation
#Step 2

print(insurances_dataset.isnull().sum())

print(insurances_dataset.duplicated().sum())


insurances_dataset = insurances_dataset.drop_duplicates()


insurances_dataset["sex"] = insurances_dataset["sex"].astype(str)


bmi_conditions = [
   insurances_dataset["bmi"]<18.25,
   insurances_dataset["bmi"]<25,
   insurances_dataset["bmi"]<30
]
bmi_categories = ['UNDERWEIGHT','NORMAL','OVERWEIGHT','OBESE']

insurances_dataset["bmi_category"]=pd.cut(
                                            insurances_dataset["bmi"],
                                            bins=[0,18.5,25,30,100],
                                            labels=['UNDERWEIGHT','NORMAL','OVERWEIGHT','OBESE']
                                         )

insurances_dataset["age_group"] = pd.cut(
                                            insurances_dataset["age"], 
                                            bins=[0,35,60,100],
                                            labels=['YOUNG','MIDDLE-AGED','SENIOR']
                                        )




printhead(insurances_dataset)


#Exploratory Analysis
#Step 3

charges_avg = insurances_dataset["charges"].mean()
charges_min = insurances_dataset["charges"].min()
charges_max = insurances_dataset["charges"].max()

smokers_distribution = insurances_dataset["smoker"].value_counts(normalize=True).apply( lambda x: x * 100)
smokers_grouped = insurances_dataset.groupby(by="smoker")[["charges"]]
smokers_charges_total = insurances_dataset.groupby(by="smoker")[["charges"]].sum()
smokers_charges_avg =  insurances_dataset.groupby(by="smoker")[["charges"]].mean()



sex_distribution = insurances_dataset["sex"].value_counts(normalize=True).apply( lambda x: x * 100)
sex_grouped = insurances_dataset.groupby(by="sex")[["charges"]]
sex_charges_total = sex_grouped.sum()
sex_charges_avg =  sex_grouped.mean()



bmi_distribution = insurances_dataset["bmi_category"].value_counts(normalize=True).apply( lambda x: x * 100)
bmi_grouped = insurances_dataset.groupby(by="bmi_category",observed=False)[["charges"]]
bmi_charges_total = bmi_grouped.sum()
bmi_charges_avg =  bmi_grouped.mean()



age_distribution = insurances_dataset["age_group"].value_counts(normalize=True).apply( lambda x: x * 100)
age_grouped = insurances_dataset.groupby(by="age_group",observed=False)[["charges"]]
age_charges_total = age_grouped.sum()
age_charges_avg =  age_grouped.mean()




region_distribution = insurances_dataset["region"].value_counts(normalize=True).apply( lambda x: x * 100)
region_grouped = insurances_dataset.groupby(by="region",observed=False)[["charges"]]
region_charges_total = region_grouped.sum()
region_charges_avg =  region_grouped.mean()

children_distribution = insurances_dataset["children"].value_counts(normalize=True).apply( lambda x: x * 100)
children_grouped = insurances_dataset.groupby(by="children",observed=False)[["charges"]]
children_charges_total = children_grouped.sum()
children_charges_avg =  children_grouped.mean()


#Step 5
# plt.figure(figsize=(8,5))
# plt.bar(x=region_charges_avg.index,height=region_charges_avg.values)
# plt.show()

# plt.figure(figsize=(8,5))

# plt.title('Average Charges by Region')
# plt.xlabel('Region')
# plt.ylabel('Average Charges')
# plt.show()


#Region

region_charges_avg.plot(
    kind='bar', figsize=(8,8), color='skyblue',rot = 0
)

black = '#2b2b2b'
white = "#ffffff"

plt.gcf().set_facecolor(black)
plt.gca().set_facecolor(black)
plt.ylabel('Average Charges',color =white)
plt.xlabel('Region',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.title(label ='Average Charges by Region',color=white)
plt.show()
plt.close()


#Age

age_grouped = insurances_dataset.groupby(by="age")["charges"].mean()

age_grouped.plot(kind="line",color='skyblue')
plt.gca().set_facecolor(black)
plt.gcf().set_facecolor(black)
plt.xlabel('Age',color=white)
plt.ylabel('Average Charges',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.title(label ='Average Charges by Age',color=white)
plt.show()



#Smokinkg

smokers_distribution.plot.pie(y=smokers_distribution.values,colors=["blue","skyblue"])
plt.gcf().set_facecolor(black)
plt.setp(plt.gca().texts, color=white)
plt.title('Smoker vs Non-Smoker', color='white')
plt.ylabel('')
plt.show()


# smokers_charges_total.plot.pie(y="charges",colors=["blue","skyblue"])
sns.boxplot(x="smoker",y="charges",data = insurances_dataset)

plt.gca().set_facecolor(black)
plt.gcf().set_facecolor(black)
plt.setp(plt.gca().texts, color=white)
plt.title('Smoker vs Non-Smoker by charges', color='white')
plt.xlabel('Smoker',color=white)
plt.ylabel('Charges',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.ylabel('')
plt.show()
plt.close()

#Step 6

sns.histplot(data = insurances_dataset,bins=100,x="charges")

plt.gca().set_facecolor(black)
plt.gcf().set_facecolor(black)
plt.setp(plt.gca().texts, color=white)
plt.title('Charges distribution', color='white')
plt.xlabel('Charges',color=white)
plt.ylabel('Count',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.ylabel('')
plt.show()
plt.close()

print(insurances_dataset["charges"].mean())
print(insurances_dataset["charges"].median())



sns.scatterplot(data=insurances_dataset,x="bmi",y="charges",hue="bmi_category")
plt.gca().set_facecolor(black)
plt.gcf().set_facecolor(black)
plt.setp(plt.gca().texts, color=white)
plt.title('BMI VS CHARGES', color='white')
plt.xlabel('BMI',color=white)
plt.ylabel('Charges',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.ylabel('')
plt.show()
plt.close()


bmi_smoking = insurances_dataset.pivot_table(values="charges",index="smoker",columns="bmi_category",aggfunc='mean')



sns.heatmap(data = bmi_smoking,fmt=".0f",annot=True,)
plt.gca().set_facecolor(black)
plt.gcf().set_facecolor(black)
plt.setp(plt.gca().texts, color='green')
plt.title('BMI & SMOKING', color='white')
plt.xlabel('BMI',color=white)
plt.ylabel('SMOKING',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.ylabel('')
plt.show()



age_smoking = insurances_dataset.pivot_table(values="charges",index="smoker",columns="age_group",aggfunc='mean')

sns.heatmap(data = age_smoking,fmt=".0f",annot=True,)
plt.gca().set_facecolor(black)
plt.gcf().set_facecolor(black)
plt.setp(plt.gca().texts, color='green')
plt.title('AGE & SMOKING', color='white')
plt.xlabel('SMOKING',color=white)
plt.ylabel('AGE',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.ylabel('')
plt.show()


bmi_age = insurances_dataset.pivot_table(values="charges",index="bmi_category",columns="age_group",aggfunc='mean')

sns.heatmap(data = bmi_age,fmt=".0f",annot=True,)
plt.gca().set_facecolor(black)
plt.gcf().set_facecolor(black)
plt.setp(plt.gca().texts, color='green')
plt.title('AGE & BMI', color='white')
plt.xlabel('AGE',color=white)
plt.ylabel('BMI',color =white)
plt.xticks(color=white)
plt.yticks(color=white)
plt.ylabel('')
plt.show()
