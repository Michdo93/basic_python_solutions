from robot_control_class import RobotControl
from task1 import get_highest_lowest

hl = get_highest_lowest()

with open('highest.txt','w') as f:
    f.write(str(hl[0]))

with open('lowest.txt','w') as f:
    f.write(str(hl[1]))