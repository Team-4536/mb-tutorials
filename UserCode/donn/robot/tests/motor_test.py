def test_motor_stops_when_disabled(control, robot):
  with control.run_robot():
    control.step_timing(seconds=1, autonomous=False, enabled=True)
    robot.motor.set(0.5)
    control.step_timing(seconds=1, autonomous=False, enabled=False)
    assert robot.motor.get() == 0
