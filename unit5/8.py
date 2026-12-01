import matplotlib.pyplot as plt

# 1. Line Chart
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y)
plt.title("Line Chart")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()

# 2. Bar Chart
names = ["Rahul", "Amit", "Priya"]
marks = [80, 65, 90]
plt.bar(names, marks)
plt.title("Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 3. Histogram
data = [1, 2, 2, 3, 3, 3, 4, 4, 5]
plt.hist(data, bins=5)
plt.title("Histogram")
plt.show()

# 4. Pie Chart
sizes = [40, 30, 20, 10]
labels = ["A", "B", "C", "D"]
plt.pie(sizes, labels=labels, autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()
