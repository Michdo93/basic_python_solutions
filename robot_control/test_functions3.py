from robot_control_class import RobotControl

robotcontrol = RobotControl()

print (robotcontrol.move_straight_time("forward", 0.3, 5))
print (robotcontrol.turn("clockwise", 0.3, 7))