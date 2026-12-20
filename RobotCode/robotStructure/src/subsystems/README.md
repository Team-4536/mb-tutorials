# Subsystems

The parts of the [example project](../README.md). Each subsystem has `init`, `periodic`, `disabled` and `publish` methods.

| File | What it is |
| ------ | ------------ |
| `subsystem.py` | The blueprint every subsystem follows |
| `inputs.py` | Reads the controllers and turns them into what the drivers want |
| `desiredState.py` | The "what the drivers want" object passed to each subsystem |
| `myExample.py` | A small example to experiment with |
| `LEDSignals.py` | An example that controls LEDs over CAN |
| `utils.py` | Keeps track of time between loops |
| `networkTablesMixin.py` | Helpers for publishing values to NetworkTables |
