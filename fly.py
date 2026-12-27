from pymavlink import mavutil

drone = mavutil.mavlink_connection("udp:127.0.0.1:14551")
drone.wait_heartbeat()
print("Found the drone")


def wait_until_at(north, east, up):
    while True:
        p = drone.recv_match(type="LOCAL_POSITION_NED", blocking=True)
        if abs(p.x - north) < 1 and abs(p.y - east) < 1 and abs(-p.z - up) < 1:
            return


def go_to(north, east, up):
    print("Going to", north, east)
    drone.mav.set_position_target_local_ned_send(
        0, drone.target_system, drone.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED, 0b110111111000,
        north, east, -up, 0, 0, 0, 0, 0, 0, 0, 0)
    wait_until_at(north, east, up)


drone.set_mode("GUIDED")
drone.arducopter_arm()
drone.motors_armed_wait()
print("Motors on")

drone.mav.command_long_send(
    drone.target_system, drone.target_component,
    mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0,
    0, 0, 0, 0, 0, 0, 10)
wait_until_at(0, 0, 10)
print("Ten metres up")

go_to(40, 0, 10)
go_to(40, 40, 10)
go_to(0, 40, 10)
go_to(0, 0, 10)

drone.set_mode("RTL")
print("Coming home")
