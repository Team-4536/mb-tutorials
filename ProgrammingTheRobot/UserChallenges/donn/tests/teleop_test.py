def test_teleop_timer_counts_up(control, robot):
  with control.run_robot():
    control.step_timing(seconds=2, autonomous=False, enabled=True)
    assert robot.timer.get() > 1
