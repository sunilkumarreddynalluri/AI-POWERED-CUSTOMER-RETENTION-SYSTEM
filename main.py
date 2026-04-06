import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
from logging import info
import os
import sys
import warnings
warnings.filterwarnings('ignore')
#modularziation
import logging
from logging_code import setup_logging
logger = setup_logging('main')

#importings
from sklearn.model_selection import train_test_split

from handling_missing_values_Mode import handling_missing#calling the missing values file
from Variable_Transformation import var_transformation
from Outliers_handling import outlier_handling
from feature_selection import Filter_Methods
from cat_num import cat_to_numeric
from data_balancing import Data_Balancer
from feature_scaling import feature_scale
from All_models import common
from hyperparameter_tuning import tuning




class CHURN:
    def __init__(self,path):
        try:
            self.path = path
            self.df = pd.read_csv(self.path)#loading the data into variable
            logger.info(f'Total Data size:{self.df.shape}')
            logger.info((f'Before new columns:\n{self.df.columns}'))

            self.conditions = [self.df['PaymentMethod']=='Electronic check',
                               self.df['PaymentMethod']=='Mailed check',
                               self.df['PaymentMethod']=='Bank transfer (automatic)']
            self.choices = [
                'Reliance-jio',
                'Airtel',
                'Vodafone'
                       ]
            self.df['Telecom_Partner']=np.select(self.conditions,self.choices,default='BSNL')
            logger.info(f'After update file is:\n{self.df}')
            logger.info(f'After updated datasize is:\n :{self.df.shape}')
            logger.info(f'After updated columns is:\n : {self.df.columns}')
            logger.info(f'checking for Null values')

            logger.info(f'{self.df.isnull().sum()}')

            logger.info(f'=================================')
            #converting the total charge's into numeric
            self.df['TotalCharges'] = self.df['TotalCharges'].replace(" ", np.nan)
            self.df['TotalCharges'] = pd.to_numeric(self.df['TotalCharges'])
            logger.info(f'{self.df.info()}')


            #x=independent and y=dependent
            self.X=self.df.drop('Churn',axis=1)
            self.y=self.df['Churn']


            logger.info(f'checking the column names X:{self.X.columns}')
            logger.info(f'checking the shape of y:{self.y.shape}')
            self.X_train,self.X_test,self.y_train,self.y_test=train_test_split(self.X,self.y,test_size=0.2,random_state=45)
            #Here converting the actual point from string(yes/no)to numerical(1/0)
            self.y_train=self.y_train.map({'Yes':1,'No':0}).astype(int)
            self.y_test=self.y_test.map({'Yes':1,'No':0}).astype(int)
            logger.info(f'Train data size {self.X_train.shape} and {self.y_train.shape}')
            logger.info(f'Test data size {self.X_test.shape} and {self.y_test.shape}')
            logger.info(self.y_train)
            logger.info(self.y_test)

        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            logger.info(f'Error in lineno {er_line.tb_lineno} due to {er_type} and Reason {er_msg}')


    def missing_values(self):
        try:
            logger.info(f'================================')
            logger.info(f'Before replacing Train null values : {self.X_train.isnull().sum()}')
            logger.info(f'Before replacing Train null values : {self.X_test.isnull().sum()}')

            self.X_train, self.X_test = handling_missing(self.X_train, self.X_test)

            logger.info(f'After replacing Train null values : {self.X_train.isnull().sum()}')
            logger.info(f'After replacing Train null values : {self.X_test.isnull().sum()}')

        except Exception as e:
            er_type,er_msg,er_line=sys.exc_info()
            logger.info(f'Error in lineno{er_line.tb_lineno} due to {er_type} and Reason {er_msg}')

    def data_seperation(self):
        try:
            self.X_train_num_cols = self.X_train.select_dtypes(exclude='object')
            self.X_test_num_cols = self.X_test.select_dtypes(exclude='object')

            self.X_train_cat_cols = self.X_train.select_dtypes(include='object')
            self.X_test_cat_cols = self.X_test.select_dtypes(include='object')

            logger.info(f"{self.X_train_num_cols.columns} : {self.X_train_num_cols.shape}")
            logger.info(f"{self.X_test_num_cols.columns} : {self.X_test_num_cols.shape}")
            logger.info(f"==============================================================================")
            logger.info(f"{self.X_train_cat_cols.columns} : {self.X_train_cat_cols.shape}")
            logger.info(f"{self.X_test_cat_cols.columns} : {self.X_test_cat_cols.shape}")

        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            logger.info(f"Error in line no : {er_line.tb_lineno} due to : {er_msg}")

    def variable_transformation(self):
        try:
            logger.info(f'Before vairable transformation train column names : {self.X_train_num_cols.columns}')
            logger.info(f'Before variable transformation test column names : {self.X_test_num_cols.columns}')
            self.X_train_num_cols, self.X_test_num_cols = var_transformation(self.X_train_num_cols, self.X_test_num_cols)
            logger.info(f'After vairable transformation train column names : {self.X_train_num_cols.columns}')
            logger.info(f'After variable transformation test column names : {self.X_test_num_cols.columns}')

        except Exception as e:
            err_type, err_msg, err_line = sys.exc_info()
            logger.info(f' Error in line no: {err_line.tb_lineno} due to : {err_msg}')

    def outlier(self):
        try:
            logger.info('---------------------Outlier Handling-----------------------------')
            logger.info(f'Before outlier training data shape : {self.X_train_num_cols.shape} \n Before outlier traning data columns : {self.X_train_num_cols.columns}')
            logger.info(f'Before outlier testing data shape : {self.X_test_num_cols.shape} \n Before outlier testing data columns : {self.X_test_num_cols.columns}')

            self.X_train_num_cols, self.X_test_num_cols = outlier_handling(self.X_train_num_cols, self.X_test_num_cols)

        except Exception as e:
            err_type, err_msg, err_line = sys.exc_info()
            logger.info(f' Error in line no: {err_line.tb_lineno} due to : {err_msg}')
    def feature_select(self):
        try:
            logger.info('---------------------feature selection-----------------------------')
            logger.info(f'Before feature_selection training data shape : {self.X_train_num_cols.shape} \n Before feature_selection traning data columns : {self.X_train_num_cols.columns}')
            logger.info(f'Before feature_selection testing data shape : {self.X_test_num_cols.shape} \n Before feature_selection testing data columns : {self.X_test_num_cols.columns}')

            self.X_train_num_cols, self.X_test_num_cols,self.y_train = Filter_Methods(self.X_train_num_cols, self.X_test_num_cols,self.y_train,self.y_test)

        except Exception as e:
            err_type, err_msg, err_line = sys.exc_info()
            logger.info(f' Error in line no: {err_line.tb_lineno} due to : {err_msg}')

    def categorial_to_numerical(self):
        try:
            self.X_train_cat_cols, self.X_test_cat_cols = cat_to_numeric(self.X_train_cat_cols,
                                                                           self.X_test_cat_cols)

            self.X_train_num_cols.reset_index(drop=True, inplace=True)
            self.X_train_cat_cols.reset_index(drop=True, inplace=True)
            self.X_test_num_cols.reset_index(drop=True, inplace=True)
            self.X_test_cat_cols.reset_index(drop=True, inplace=True)

            self.Training_data = pd.concat([self.X_train_num_cols, self.X_train_cat_cols], axis=1)
            self.Testing_data = pd.concat([self.X_test_num_cols, self.X_test_cat_cols], axis=1)

            logger.info(f'Total Training Data is : {self.Training_data.columns} \n and it shape : {self.Training_data.shape} ')
            logger.info(f'Total Testing Data is : {self.Testing_data.columns} \n and it shape : {self.Testing_data.shape}')
        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            logger.info(f'Error in lineno {er_line.tb_lineno} due to {er_type} and Reason {er_msg}')

    def Data_Balancing(self):
        try:

            logger.info(f'========================= Data Balancing ================================')

            logger.info(f'Before Data Balanced the {self.Training_data.columns} and it is shape {self.Training_data.shape}')
            self.Training_data_bal, self.y_train_bal = Data_Balancer(self.Training_data, self.Testing_data,
                                                                         self.y_train, self.y_test)
            logger.info(f'After balancing the data {self.Training_data_bal.columns} and it is shape : {self.Training_data_bal.shape}')
            logger.info(f' After balancing the data {self.y_train_bal.shape}')


        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            logger.info(f'Error in lineno {er_line.tb_lineno} due to {er_type} and Reason {er_msg}')

    def feature_scaler(self):
        try:
            logger.info(f' Before applying the feature scaling Training data {self.Training_data_bal.columns} and its shape {self.Training_data_bal.shape}')
            logger.info(f' Before applying the feature scaling Testing data {self.Testing_data} and its shape {self.Testing_data.shape} ')
            feature_scale(self.Training_data_bal,self.y_train_bal,self.Testing_data,self.y_test)

            logger.info(f' After applying the feature scaling Training data {self.Training_data_bal} {self.Training_data_bal.shape}')
            logger.info(f' After applying the feature scaling Testing data {self.Testing_data.shape}')


        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            logger.info(f'Error in lineno {er_line.tb_lineno} due to {er_type} and Reason {er_msg}')

    def all_models(self):
        try:
            self.Training_data_bal_sc, self.y_train_bal, self.Testing_data_sc, self.y_test = common(
                self.Training_data_bal_sc, self.y_train_bal, self.Testing_data_sc, self.y_test)
        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            logger.info(f'Error in lineno {er_line.tb_lineno} due to {er_type} and Reason {er_msg}')

    def hyperparameter(self):
        try:
            tuning(self.Training_data_bal_sc, self.y_train_bal, self.Testing_data_sc, self.y_test)

        except Exception as e:
            er_type, er_msg, er_line = sys.exc_info()
            logger.info(f'Error in lineno {er_line.tb_lineno} due to {er_type} and Reason {er_msg}')
if __name__=='__main__':
    try:
        obj=CHURN('WA_Fn-UseC_-Telco-Customer-Churn (1).csv')
        obj.missing_values()
        obj.data_seperation()
        obj.variable_transformation()
        obj.outlier()
        obj.feature_select()
        obj.categorial_to_numerical()
        obj.Data_Balancing()
        obj.feature_scaler()
        #obj.all_models()
        #obj.hyperparameter()
    except Exception as e:
        er_type, er_msg, er_line = sys.exc_info()
        logger.info(f"Error in line no : {er_line.tb_lineno} due to : {er_msg}")
