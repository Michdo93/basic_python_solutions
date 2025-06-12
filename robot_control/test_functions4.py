from robot_control_class import RobotControl

robotcontrol = RobotControl()
#robotcontrol.stop_robot()
robotcontrol.move_straight_time("forward", 0.3, 3)
robotcontrol.turn("counter-clockwise", 0.3, 8)
robotcontrol.move_straight_time("forward", 0.3, 7)
robotcontrol.turn("counter-clockwise", 0.3, 8)
robotcontrol.move_straight_time("forward", 0.3, 7)
