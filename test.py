# Assignment 3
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


def main():
    ###Call the plot function to visualize the data###
    plot()
    

if __name__ == "__main__":
    main()






















# Assignment 3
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

# Example data: fictional weekly ice cream sales
weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
sales = [14, 18, 20, 22, 24, 35, 30]

# Convert lists to a pandas DataFrame
icecream_df = pd.DataFrame({
    "Day": weekdays,
    "Scoops Sold": sales
})

###Visualize the data by using Seaborn to create a scatter plot showing temperature vs. ice cream sales. Color the points based on  the"hot_day" status.  Include a grid and a regression line to highlight any trends.###


def plot():
    # Create a simple Seaborn scatter plot 
    print(icecream_df)
    sns.scatterplot(data=icecream_df,
                    x="Day",
                    y="Scoops Sold",
                    hue="hot_day",
                    palette={True: "red", False: "blue"},
                    s=100)
    grid(True, axis='y', 
            linestyle='--', 
            color='pink', 
            alpha=0.7)
    sns.regplot(x="Day", 
                y="Scoops Sold", 
                data=icecream_df, 
                scatter=False, 
                color='blue') 
                             
    plt.title("Number of Ice Cream Scoops Sold Each Day")
    plt.ylabel("Scoops Sold")
    plt.xlabel("Day of Week")
    plt.show()


def main():
    plot()
    

if __name__ == "__main__":
    main()





""" # Regression line
    sns.regplot(
        data=df,
        x="temperature",
        y="sales",
        scatter=False,
        color="gray",
        line_kws={"linestyle": "--"}
    ) """



















    # Assignment 3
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


# Example data: fictional weekly ice cream sales
weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
sales = [14, 18, 20, 22, 24, 35, 30]

# Convert lists to a pandas DataFrame
icecream_df = pd.DataFrame({
    "Day": weekdays,
    "Scoops Sold": sales
})

###Visualize the data by using Seaborn to create a scatter plot showing temperature vs. ice cream sales. Color the points based on  the"hot_day" status.  Include a grid and a regression line to highlight any trends.###


def plot():
    # Create a simple Seaborn barplot
    ax = sns.barplot(x="Day", y="Scoops Sold", data=icecream_df, palette="coolwarm")
    ax.grid(True, axis='y', linestyle='--', color='pink', alpha=0.7)
    plt.title("Number of Ice Cream Scoops Sold Each Day")
    plt.ylabel("Scoops Sold")
    plt.xlabel("Day of Week")
    plt.show()


def main():
    plot()
    # plot_sales_vs_temperature(df)
    # plot_sales_with_trendline(df)
    # plot_sales_with_trendline_and_outliers(df)
    # plot_sales_with_trendline_and_outliers_and_annotations(df)

if __name__ == "__main__":
    main()





