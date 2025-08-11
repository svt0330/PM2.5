# -*- coding: utf-8 -*-
"""
Created on Thu Dec  7 09:44:57 2023

@author: user
"""

import pandas as pd

aqi = pd.read_csv("aqx_p_02.csv")
aqi_pm25 = aqi[["site","county","pm25"]]

print("簡單列出所有資料中的前幾列：")
print(aqi.head())
print(end = "\n")

print("簡單列出需要的前幾列資料：")
print(aqi_pm25.head())
print(end = "\n")

print("取得敘述統計資料：")
print(aqi_pm25["pm25"].describe())
print(end = "\n")

maxindex = aqi_pm25["pm25"].idxmax()
print("PM2.5最高的城市：")
print(aqi_pm25.iloc[maxindex])
minindex = aqi_pm25["pm25"].idxmin()
print("PM2.5最低的城市：")
print(aqi_pm25.iloc[minindex])
print(end = "\n")

print("有沒有N\A值：")
print(aqi_pm25.index[aqi_pm25["pm25"].isna()])
print(end = "\n")

aqi_pm25_removed = aqi_pm25.dropna(axis=0,how="any")
print("移除N\A值的新資料：")

print(aqi_pm25_removed)
print("舊資料與新資料的比較：")
print(aqi_pm25.shape,aqi_pm25_removed.shape)
print(end = "\n")

aqi_pm25_filled = aqi_pm25.fillna(0)
print("給N\A值代0的舊資料與新資料的平均：")
print(aqi_pm25_removed["pm25"].mean())
print(aqi_pm25_filled["pm25"].mean())