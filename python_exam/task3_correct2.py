from task3 import ExamControl

ec = ExamControl()
ec.main()
lf = ec.get_laser_readings()

with open('leftf.txt','w') as f:
    f.write(str(lf[0]))

with open('rightf.txt','w') as f:
    f.write(str(lf[1]))