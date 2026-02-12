#Question 5

import pandas as pd
import numpy as np

dataframe_for_student=pd.read_csv("C:/Users/et827/Downloads/student.csv")
#putting csv file into dataframe_for_student

conditions_for_grade_band=[dataframe_for_student["grade"] <=9,
                           (dataframe_for_student["grade"] >=10) & (dataframe_for_student["grade"]<=14),
                           dataframe_for_student["grade"]>=15
                           ]
#conditions for grade band for low, medium, and high

labels_for_grade_conditions=["Low", "Medium", "High"]
#labels for each column

dataframe_for_student["grade_band"]=np.select(conditions_for_grade_band,labels_for_grade_conditions,default="Unknown")
#looking at each student grade and deciding which text label to assign it

summary_table=dataframe_for_student.groupby("grade_band").agg(
    number_of_students=("grade_band", "count"),
    average_absences=("absences","mean"),
    internet_percentage=("internet", "mean")
)
#splitting the table into seperate groups based on the value we have in grade_band


summary_table["internet_percentage"]*=100
#converting the proportion into a percentage

print(summary_table) #printing to check code

summary_table.to_csv("student_bands.csv") #saving table into csv file