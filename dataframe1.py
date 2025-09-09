# -*- coding: utf-8 -*-
"""
Created on Mon Oct  7 17:16:42 2024

@author: DELL
"""
'''hi'''
import pandas as pd
x=pd.DataFrame(columns=["A","B","C"])
x1=[1,2,3]
x2=[1,2,3]
x3=[1,2,3]
x["A"]=pd.Series(x1)
x["B"]=pd.Series(x2)
x["C"]=pd.Series(x3)

x
