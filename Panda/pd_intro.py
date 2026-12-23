import pandas as pd


def main():
    print("Welcome to the Panda module!")
    # Add more functionality here as needed
    # df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    # print("Sample DataFrame:", df)
    df = pd.read_csv('exercise.csv', sep='\s*,\s*', engine='python')
    print(df)

if __name__ == "__main__":
    main()