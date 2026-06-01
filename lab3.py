#modules 
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

#load the dataset
dataset = pd.read_csv('Housing.csv')

#print the dataset
print(dataset.head())

#print the shape of the dataset
print(dataset.shape)

#print the columns of the dataset
print(dataset.columns)