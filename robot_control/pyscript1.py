from robot_control_class import RobotControl

rc = RobotControl()

a = rc.get_laser(49)

print ("The distance measured is: ", a, " m.")