# კორელაციის განმსაზღვრელი მოდელი
# შესაძლობები: 1. თვისებრივი მონაცემების რაოდენიბრივად გარდაქმნა 2. მრავალი მნიშვნელობის მქონე ცვლადებს შორის ურთიერთობის ანალიზი 3. შედეგების ვიზუალიზაცია


import pandas as pd
import re
from sklearn.preprocessing import OneHotEncoder
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt


# 1. INITIALIZING CLASS
class StanceModel3:
    def __init__(self,  
                 train_path: str = "/Users/macuser/Desktop/final_python/training2.csv",  # path to train file
                 ):
        self.train_path = train_path #initializing data path
        self.train_df = self._load_and_ensure_abc(self.train_path) #protecting and initialising csv to dataframe
        # Placeholders / components
        self.encoder_B = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
        self.encoder_C = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
       
        

    # 2. PREPARING DATA: CLEAN, ENCODE
    def _load_and_ensure_abc(self, path: str):
        try:
            # Load the DataFrame with semicolon as a delimiter
            df = pd.read_csv(path, delimiter=';', on_bad_lines='skip') #loading csv in dataframe
            print("DataFrame loaded successfully from:", path)
            
            print("First 5 rows of the DataFrame:\n", df.head()) # checking if dataframe was loaded
            
            required_columns = ['B', 'C']
            for col in required_columns:
                if col not in df.columns:
                    raise ValueError(f"The required columns are missing")
            return df
        except Exception as e:
            print (f"Error processing file {path}: {e}") 


    
    def clean_text(self, text: str) -> str:             
        if pd.isna(text):
            return ""
        text = str(text)  # Convert input text to string
        text = re.sub(r'[^\w\s,]', '', text)  # Remove punctuation
        text = re.sub(r'http\S+|www.\S+', ' ', text)  # Remove URLs
        text = text.replace("\n", " ")  # Replace new lines with space 
        return text  # Return cleaned text

    def clean_data(self):
        # Apply text cleaning to the relevant columns
        if 'B' in self.train_df.columns:
            self.train_df['B'] = self.train_df['B'].apply(self.clean_text) #აქ კოდი == თაც მუშაობდა და რატომ ჩამისწორა ჩატჯიპიტიმ?)
        if 'C' in self.train_df.columns:
            self.train_df['C'] = self.train_df['C'].apply(self.clean_text)

        print("Text data cleaned for columns B and C.")

    def encode_b_c(self):  
        # Fit OneHotEncoders on the 'B' and 'C' columns in the training data
        self.encoder_B.fit(self.train_df[['B']])
        self.encoder_C.fit(self.train_df[['C']])

        # Transforming data in B and C to numerical values (0 or 1)
        B_encoded = self.encoder_B.transform(self.train_df[['B']])
        C_encoded = self.encoder_C.transform(self.train_df[['C']])

        # Convert the encoded arrays to DataFrame 
        B_encoded_df = pd.DataFrame(B_encoded, columns=self.encoder_B.get_feature_names_out())
        C_encoded_df = pd.DataFrame(C_encoded, columns=self.encoder_C.get_feature_names_out())

        print("B and C encoded")
        print("First 5 rows of B Encoded DataFrame:\n", B_encoded_df.head())  # Show first 5 rows of B_encoded_df
        print("First 5 rows of C Encoded DataFrame:\n", C_encoded_df.head())  # Show first 5 rows of C_encoded_df
        
        return B_encoded_df, C_encoded_df  # Return DataFrames for better usability
        
    
    def prepare_data(self):
        
        # Encode B and C columns
        B_encoded_df, C_encoded_df = self.encode_b_c() 
        
        # combined encoded dataframes from B and C
        combined_df = pd.concat([B_encoded_df, C_encoded_df], axis=1)

        # target variables based on encoded DataFrames
        y = C_encoded_df  # y is now directly taken from the encoded C DataFrame
        X = combined_df   # X is the combined DataFrame of B and C

        print (X)
        
        return X, y  # Return features and labels for analysis
        

    def compare_relationships(self):
        # Use the properly encoded data for B and C
        B_encoded_df, C_encoded_df = self.encode_b_c()  # Get both encoded DataFrames

        # Combine the encoded DataFrames into a single DataFrame
        combined_df = pd.concat([B_encoded_df, C_encoded_df], axis=1)

        # Calculate the correlation matrix for the combined DataFrame
        correlation_matrix = combined_df.corr()

        print(correlation_matrix) #checking correlation matrix

        return self.plot_correlation_heatmap(correlation_matrix)        # correlation heatmap ცოტა მახინჯია, ვერ გავიგე როგორ გავალამაზო
        
    
    def plot_correlation_heatmap(self, correlation_matrix):
        # Set up the matplotlib figure
        plt.figure(figsize=(12, 10))  # the figure sizes

        # Create the heatmap with the provided correlation matrix
        sns.heatmap(
            correlation_matrix,
            annot=True,                  # Annotate with the correlation values
            fmt=".2f",                  # annotations to two decimal points
            cmap="coolwarm",            # color map
            square=True,                # square aspect ratio
            linewidths=0.5,            # lines between cells
            cbar_kws={"shrink": .8}    # Color bar properties
        )

        # the heatmap
        plt.title("Correlation Heatmap Between Trump (B) and Biden (C) Supporters", fontsize=14)
        plt.ylabel("C")  # Label for Y-axis
        plt.xlabel("B")  # Label for X-axis
        plt.show()  # Display the heatmap
        

# calling the model with the paths to the training dataset
model = StanceModel3(
    train_path="/Users/macuser/Desktop/final_python/training2.csv")

model.compare_relationships ()

    


    