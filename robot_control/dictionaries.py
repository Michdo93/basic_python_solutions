from robot_control_class import RobotControl

rc = RobotControl()

l = rc.get_laser_full()

dict = {"P0": l[0], "P10": l[10], "P20": l[20], "P30": l[30], "P40": l[40], "P50": l[50], "P60": l[60],"P70": l[70], "P80": l[80],"P90": l[90], "P99": l[99]}

print (dict)