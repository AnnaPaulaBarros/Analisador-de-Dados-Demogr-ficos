
import pandas as pd


def calculate_demographic_data(print_data=True):

    # Read data
    df = pd.read_csv('adult.data.csv')

    # 1. How many people of each race?
    race_count = df['race'].value_counts()

    # 2. Average age of men
    men = df[df['sex'] == 'Male']
    average_age_men = round(men['age'].mean(), 1)

    # 3. Percentage of people with a Bachelor's degree
    bachelors = df[df['education'] == 'Bachelors']
    percentage_bachelors = round(
        len(bachelors) / len(df) * 100, 1
    )

    # 4. Percentage of people with advanced education
    # who earn more than 50K
    higher_education = df[
        df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    higher_education_rich = higher_education[
        higher_education['salary'] == '>50K'
    ]

    higher_education_rich_percentage = round(
        len(higher_education_rich) / len(higher_education) * 100, 1
    )

    # 5. Percentage of people without advanced education
    # who earn more than 50K
    lower_education = df[
        ~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    lower_education_rich = lower_education[
        lower_education['salary'] == '>50K'
    ]

    lower_education_rich_percentage = round(
        len(lower_education_rich) / len(lower_education) * 100, 1
    )

    # 6. Minimum number of hours worked per week
    min_work_hours = df['hours-per-week'].min()

    # 7. Percentage of people who work the minimum hours
    # and earn more than 50K
    num_min_workers = df[
        df['hours-per-week'] == min_work_hours
    ]

    rich_min_workers = num_min_workers[
        num_min_workers['salary'] == '>50K'
    ]

    rich_percentage = round(
        len(rich_min_workers) / len(num_min_workers) * 100, 1
    )

    # 8. Country with the highest percentage of people
    # earning more than 50K
    country_earning = df.groupby('native-country').apply(
        lambda x: (x['salary'] == '>50K').mean()
    )

    highest_earning_country = country_earning.idxmax()

    highest_earning_country_percentage = round(
        country_earning.max() * 100, 1
    )

    # 9. Most popular occupation in India among people
    # earning more than 50K
    india_rich = df[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K')
    ]

    top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with higher education that earn >50K:", higher_education_rich_percentage)
        print("Percentage without higher education that earn >50K:", lower_education_rich_percentage)
        print("Min work time:", min_work_hours, "hours/week")
        print("Percentage of rich among minimum workers:", rich_percentage)
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich people in country:", highest_earning_country_percentage)
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich_percentage,
        'lower_education_rich': lower_education_rich_percentage,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
