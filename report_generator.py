def calculateAverage(mark1,mark2,mark3):
    avg = (mark1+mark2+mark3)/3
    return avg

def getGrade(grade):
    if grade >= 80:
        return "A"
    elif grade >=70 and grade <=79 :
        return "B"
    elif grade >=60 and grade <=69 :
        return "c"
    elif grade >=50 and grade <=59 :
        return "D"
    else:
        return "E"


def studentReport(name,frontend,backend,design,average,grade):
    return {
    'Name':name,
    'Frontend':frontend,
    'Backend': backend,
    'Design': design,
    'Average':average,
    'grade':grade

}

name= input("please enter your name:")
frontend=int(input( "please enter frontend mark:"))
backend=int(input("please enter backend mark:"))
design=int(input("please enter design mark:"))

Average= calculateAverage(frontend,backend,design)
Grade= getGrade(Average)
Final_report = studentReport(name,frontend,backend,design,Average,Grade)
print(Final_report)



