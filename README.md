# ArduPilot simulator tutorials: the scripts

The code from my ArduPilot tutorials on YouTube ([Arnav Verma](https://www.youtube.com/@ArnavVermaBuilds)). Everything here was flown in ArduPilot's simulator (SITL) on Ubuntu 24.04, not on a real drone.

You need ArduPilot set up for the simulator first: [ArduPilot's guide](https://ardupilot.org/dev/docs/building-setup-linux.html).

## fly.py: fly a square with Python

Takes off to 10 m, flies a 40 m square, comes home and lands.

```bash
# in the ardupilot folder
sim_vehicle.py -v copter --console --map -w --out 127.0.0.1:14551

# in a second terminal, once the drone is ready to arm
python3 fly.py
```

`--out` opens a second port for the script. QGroundControl uses 14550. The script uses pymavlink, which ArduPilot's install script already put on your computer.

It also works with the drone in Gazebo, without any changes.

## hello.lua and circle.lua: run a script on the drone itself

`hello.lua` sends one message to your ground station. `circle.lua` takes over in Guided mode above 9 m and flies a circle, 20 m in radius, at 10 m height.

1. In the simulator's terminal: `param set SCR_ENABLE 1`, then `reboot`. The `scripts` folder appears after that.
2. Copy the `.lua` files into `ardupilot/scripts`.
3. Load them: `scripting restart`
4. Take off to 10 m in QGroundControl. The script takes over.
5. To take over again, press Return. Any mode other than Guided stops the script's control.

## Before you try it on a real drone

I haven't. These are short teaching scripts: they don't check the battery, the fence or what is around the drone.

## Licence

[MIT](LICENSE)
