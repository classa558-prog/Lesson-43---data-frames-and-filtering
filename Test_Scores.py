import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah", "Ian", "Jack", "Kate", "Liam", "Mia", "Noah", "Olivia", "Paul", "Quinn", "Ryan", "Sophia", "Tom"],
    "Math": [85, 92, 78, 90, 88, 95, 80, 87, 91, 84, 89, 93, 76, 82, 94, 81, 86, 79, 83, 77],
    "Science": [90, 85, 88, 92, 91, 87, 89, 84, 86, 93, 82, 80, 94, 81, 83, 95, 78, 79, 77, 76],
    "English": [88, 90, 85, 87, 92, 91, 89, 86, 84, 83, 95, 82, 81, 94, 80, 79, 78, 77, 76, 75],
    "History": [82, 88, 90, 85, 87, 91, 89, 84, 86, 83, 92, 80, 81, 94, 78, 79, 77, 76, 75, 74],
    "CS": [85, 92, 78, 90, 88, 95, 80, 87, 91, 84, 89, 93, 76, 82, 94, 81, 86, 79, 83, 77]
}
df = pd.DataFrame(data)
df["Total"] = df[["Math", "Science", "English", "History", "CS"]].sum(axis=1)
df["Average"] = df["Total"] / 5
def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(get_grade)
df["Status"] = df["Grade"].apply(lambda x: 'Pass' if x != 'F' else 'Fail')
columns = ["Name", "Math", "Science", "English", "History", "CS", "Average", "Grade", "Status"]
pd.set_option('display.width', 200)

print(df[columns].to_string(index=False))