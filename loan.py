import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


try:
    
    file_path = r'C:\Users\ratch\OneDrive\Desktop\kpp\loan_data.xlsx'
    
    
    df = pd.read_excel(file_path)
    print(f"Success! File '{file_path}' loaded correctly.") 

    
    if '10' in df.columns:
        df = df.drop(columns=['10'])

    
    def categorize_loan_status(status):
        if status in ['Current', 'Fully Paid']:
            return 'Good'
        elif status in ['Charged Off', 'Default', 'In Grace Period', 'Late (31-120 days)', 'Late (16-30 days)']:
            return 'Bad'
        else:
            return 'Other'

    df['loan_condition'] = df['loan_status'].apply(categorize_loan_status)

    print("\nData after categorization (sample):") 
    print(df[['loan_status', 'loan_condition']].head())
    print(f"\nLoan count per condition:\n{df['loan_condition'].value_counts()}") 


    
    print("\nCreating graphs from your data...") 

    
    plt.figure(figsize=(8, 6))
    sns.countplot(x='loan_condition', data=df, palette='viridis', order=df['loan_condition'].value_counts().index)
    plt.title('Loan Condition Distribution (Actual Data)')
    plt.xlabel('Loan Condition')
    plt.ylabel('Count')
    plt.savefig('actual_loan_condition_distribution.png')
    plt.clf()

    
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='loan_condition', y='loan_amnt', data=df, palette='pastel')
    plt.title('Loan Amount vs. Loan Condition (Actual Data)')
    plt.xlabel('Loan Condition')
    plt.ylabel('Loan Amount')
    plt.savefig('actual_loan_amount_vs_condition.png')
    plt.clf()

    
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='loan_condition', y='int_rate', data=df, palette='coolwarm')
    plt.title('Interest Rate vs. Loan Condition (Actual Data)')
    plt.xlabel('Loan Condition')
    plt.ylabel('Interest Rate')
    plt.savefig('actual_interest_rate_vs_condition.png')
    plt.clf()

    
    plt.figure(figsize=(12, 8))
    sns.countplot(y='purpose', hue='loan_condition', data=df, palette='muted', order=df['purpose'].value_counts().index)
    plt.title('Loan Purpose vs. Loan Condition (Actual Data)')
    plt.xlabel('Count')
    plt.ylabel('Loan Purpose')
    plt.tight_layout()
    plt.savefig('actual_loan_purpose_vs_condition.png')
    plt.clf()

    
    plt.figure(figsize=(10, 6))
    sns.countplot(x='home_ownership', hue='loan_condition', data=df, palette='ocean', order=df['home_ownership'].value_counts().index)
    plt.title('Home Ownership vs. Loan Condition (Actual Data)')
    plt.xlabel('Home Ownership')
    plt.ylabel('Count')
    plt.savefig('actual_home_ownership_vs_condition.png')
    plt.clf()

    print("\nAnalysis complete! All graph images have been saved to the 'kpp' folder.") 

except FileNotFoundError:
    print(f"ERROR: File not found at this path: '{file_path}'") 
except Exception as e:
    print(f"An unexpected error occurred: {e}") 