import pandas as pd

with open("students.csv", "w") as f:
    f.write("Name,Age,Marks\n")
    f.write("Rahul,20,80\n")
    f.write("Amit,21,65\n")
    f.write("Priya,20,90\n")

df = pd.read_csv("students.csv")
print(df)
