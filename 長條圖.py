# -*- coding: utf-8 -*-
"""
Created on Thu Dec  7 11:10:29 2023

@author: user
"""

import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DFKai-SB"]

response = requests.get("https://data.moenv.gov.tw/api/v2/aqx_p_02?api_key=e8dd42e6-9b8b-43f8-991e-b3dee723a52d&limit=1000&sort=datacreationdate%20desc&format=JSON")
data = response.json()

json_data = pd.DataFrame(data["records"])
json_data['pm25'] = pd.to_numeric(json_data['pm25'], errors='coerce')
data = json_data.head()

Site = data["site"]
x_pos = np.arange(len(Site))
AQIValue = data["pm25"]
plt.bar(x_pos,AQIValue,align = "center",alpha = 0.7)
plt.xticks(x_pos,Site)
plt.ylabel("PM2.5")
plt.title("細懸浮微粒資料")
plt.show()
