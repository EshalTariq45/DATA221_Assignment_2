#Question 6

import pandas as pd
import numpy as np

dataframe_for_crime=pd.read_csv("C:/Users/et827/Downloads/crime.csv")
#putting csv crime file into a dataframe

dataframe_for_crime["risk"]=np.where(dataframe_for_crime["ViolentCrimesPerPop"] >= 0.50,
                                     "High-Crime",
                                     "Low-Crime")
#checking each row of ViolentCrimesPerPop and setting a condition (true/false) assigning it to either
#   high crime or low crime

average_unemployment=dataframe_for_crime.groupby("risk")["PctUnemployed"].mean()
#gathering the average for pctUnemployed

for risk_level, average in average_unemployment.items():
    print(f"the average unemployment rate for {risk_level}: {average}")
#printing average unemplotyment rate for both high crime and low crime groups in a format using  a loop