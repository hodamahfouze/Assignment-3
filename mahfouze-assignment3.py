# Assignment 3 - Ice Cream Sales and Temperature
# Author: Hoda Mahfouze


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt



sales_data = [
    {"day": "Day 1", "temperature": 75, "sales": 120},
    {"day": "Day 2", "temperature": 82, "sales": 135},
    {"day": "Day 3", "temperature": 90, "sales": 160},
    {"day": "Day 4", "temperature": 65, "sales": 80},
    {"day": "Day 5", "temperature": None, "sales": 100},
    {"day": "Day 6", "temperature": 95, "sales": 200},
    {"day": "Day 7", "temperature": 40, "sales": 20},
    {"day": "Day 8", "temperature": 88, "sales": 170},
    {"day": "Day 9", "temperature": 78, "sales": 110},
    {"day": "Day 10", "temperature": 120, "sales": 300},
    {"day": "Day 11", "temperature": 125, "sales": 0},
]



# Create a DataFrame from the sales data
df = pd.DataFrame(sales_data)

 # Remove entries with missing or unrealistic temperature values
df = df[
        (df['temperature']is not None) &
        (df['temperature'] > 30)&
        (df['temperature'] < 110)]



# Remove entries with missing or zero sales
df = df[(df['sales'] is not None) & (df['sales'] > 0)]

# Add a new column called "hot_day" that is True if temperature is above 85 degrees, otherwise set to False
df['hot_day'] = df['temperature'] > 85
#print(df)



### Visualize the data by using Seaborn to create a scatter plot showing temperature vs. ice cream sales. Color the points based on  the"hot_day" status.  Include a grid and a regression line to highlight any trends.###


def plot():
    ### Create a simple Seaborn scatter plot ### 
    print(df)
    sns.scatterplot(data=df,
                    x="temperature",
                    y="sales",
                    hue="hot_day",
                    palette={True: "red", False: "blue"},
                    s=100)
    plt.grid(True, axis='y',
             linestyle='--', 
             color='pink', 
             alpha=0.7)
    sns.regplot(x="temperature", 
                y="sales", 
                data=df, 
                scatter=False, 
                color='blue') 
                             
    plt.title("Ice Cream Sales VS Temperature")
    plt.ylabel("Ice Cream Sales")
    plt.xlabel("Temperature")
    plt.show()


# In a comment block, interpret the trend by describing what pattern is seen in the graph.
    ### Sales increse as the temperature increases.  The trend line shows a positive correlation between temperature and ice cream sales.  The red points represent hot days, which have higher sales compared to cooler days represented by blue points.  This suggests that warmer weather leads to increased ice cream consumption.### 
 

#  In a comment block, describe what you might do if you had more data.  What data would you want to get and what additional trends might be seen.  
    ### If I had more data, I would like to collect information on other factors that could influence ice cream sales, such as day of the week, holidays, promotions, and location. Additionally, I would want to gather data over a longer period to observe seasonal trends. So, I could analyze how these factors interact with temperature to affect sales and I might find that sales are higher on weekends or during specific holidays regardless of temperature.###

def main():
    ###Call the plot function to visualize the data###
    plot()
    

if __name__ == "__main__":
    main()

