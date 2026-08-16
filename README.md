# NVH_nanotec

Application interface for data acquisition and control of vibration-measurement test rigs for mechanical bearings.

## Scope

This repository defines the foundation for an NVH (Noise, Vibration, Harshness) application interface used to:

- acquire vibration and operating data from bearing test rigs,
- control rig states (start, stop, setpoint updates, safety stop),
- centralize timestamped measurement records for post-processing.

## Functional requirements

The interface must support:

1. **Data acquisition**
   - configurable sampling channels,
   - synchronized timestamps,
   - continuous capture during test execution.

2. **Rig control**
   - session initialization and shutdown,
   - parameter/setpoint updates while running,
   - deterministic stop and emergency-stop commands.

3. **Operator workflow**
   - clear session lifecycle states (idle, armed, running, stopping, fault),
   - run metadata capture (bearing ID, test recipe, operator, notes),
   - exported records suitable for vibration analysis pipelines.