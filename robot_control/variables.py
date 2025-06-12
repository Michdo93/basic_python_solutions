from robot_control_class import RobotControl

robotcontrol = RobotControl()

laser1 = robotcontrol.get_laser(0)
print ("The laser1 value received is: ", laser1)

laser2 = robotcontrol.get_laser(49)
print ("The laser2 value received is: ", laser2)

laser2 = robotcontrol.get_laser(99)
print ("The laser3 value received is: ", laser2)