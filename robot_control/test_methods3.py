from robot_control_class import RobotControl

robotcontrol = RobotControl(robot_name="summit")

msg = robotcontrol.move_straight_time("forward", 0.33, 1)
print(msg)
msg = robotcontrol.turn("clockwise", 0.55, 1)
print(msg)
msg = robotcontrol.move_straight_time("forward", 1.0, 4)
print(msg)
