from robot_control_class import RobotControl

robotcontrol = RobotControl()

a = robotcontrol.get_laser(49)

while a > 3:
    robotcontrol.move_straight()
    a = robotcontrol.get_laser(49)
    print ("Current distance to wall: %f" % a)

robotcontrol.stop_robot()

print ("Wall is at %f meters! Stop the robot!" % a)