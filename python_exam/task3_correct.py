from task3 import ExamControl

ec = ExamControl()
li = ec.get_laser_readings()

with open('lefti.txt','w') as f:
    f.write(str(li[0]))

with open('righti.txt','w') as f:
    f.write(str(li[1]))