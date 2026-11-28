from pathlib import Path

import pandas as pd

def calculate_demographic_data(print_data=True):
    df = pd.read_csv(Path(__file__).with_name("adult.data.csv"))
    
    # Question 1: Race count
    race_count = df['race'].value_counts()
    
    # Question 2: Average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)
    
    # Question 3: Percentage with Bachelors
    percentage_bachelors = round((df['education'] == 'Bachelors').sum() / len(df) * 100, 1)
    
    # Question 4: Higher education rich
    higher_ed = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_ed_rich = round((df[higher_ed]['salary'] == '>50K').sum() / len(df[higher_ed]) * 100, 1)
    
    # Question 5: Lower education rich
    lower_ed_rich = round((df[~higher_ed]['salary'] == '>50K').sum() / len(df[~higher_ed]) * 100, 1)
    
    # Question 6: Min work hours
    min_work_hours = df['hours-per-week'].min()
    
    # Question 7: Rich percentage of min workers
    min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round((min_workers['salary'] == '>50K').sum() / len(min_workers) * 100, 1)
    
    # Question 8: Highest earning country
    country_counts = df['native-country'].value_counts()
    rich_by_country = df[df['salary'] == '>50K']['native-country'].value_counts()
    highest_earning_country = (rich_by_country / country_counts).idxmax()
    highest_earning_country_percentage = round((rich_by_country / country_counts).max() * 100, 1)
    
    # Question 9: Top occupation in India
    top_IN_occupation = (
        df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
        ['occupation'].value_counts().idxmax()
    )
    
    result = {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_ed_rich,
        'lower_education_rich': lower_ed_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }

    if print_data:
        for name, value in result.items():
            print(f"{name.replace('_', ' ').capitalize()}: {value}")
    return result
