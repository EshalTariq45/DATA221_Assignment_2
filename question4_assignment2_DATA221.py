#Question 4

import pandas as pd

data_frame_for_student= pd.read_csv("C:/Users/et827/Downloads/student.csv") #loading the data set into the data frame


filtered_data_frame= data_frame_for_student[(data_frame_for_student["studytime"]>=3) &
                                            (data_frame_for_student["internet"]==1) &
                                            (data_frame_for_student["absences"]<=5)]
#filtering the data frame to match the question


filtered_data_frame.to_csv("high_engagement.csv", index=False)
#putting the filtered data into a new engagement csv. automatically creates one

print(filtered_data_frame[["grade"]])
#printing out student and their average grade- note that student technically has no column