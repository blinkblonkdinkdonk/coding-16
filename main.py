import matplotlib.pyplot as plt

student_names=["sanjay", "rahul", "karan", "wasim", "ramesh", "ajay", "sartaj", "priya"]
student_marks=[35,50,20,45,25,40,25,40]

marks_perc=[]
for x in student_marks :
    res=(x/50)*100
    marks_perc.append(res)

print(marks_perc)

def marks_line_chart():
    plt.plot(student_names,student_marks, color="red", linestyle="dashed")
    plt.title("students marks graph")
    plt.xlabel("student names")
    plt.ylabel("student marks")
    plt.show()

marks_line_chart()

def percentage_bar_chart():
    plt.bar(student_names,marks_perc, color= "purple")
    plt.title("students percentage graph")
    plt.xlabel("student names")
    plt.ylabel("student percentage")
    plt.show()

percentage_bar_chart()