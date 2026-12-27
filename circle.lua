local RADIUS = 20      -- metres
local SPEED = 5        -- metres per second
local GUIDED = 4       -- the number of Guided mode

local start = nil
local angle = 0

function update()
  local here = ahrs:get_relative_position_NED_origin()

  if not here or vehicle:get_mode() ~= GUIDED or -here:z() < 9 then
    start = nil
    return update, 200
  end

  if not start then
    start = here
    angle = 0
    gcs:send_text(6, "Starting the circle")
  end

  angle = angle + SPEED / RADIUS * 0.05

  local pos = Vector3f()
  pos:x(start:x() + RADIUS * math.sin(angle))
  pos:y(start:y() + RADIUS * (1 - math.cos(angle)))
  pos:z(-10)

  local vel = Vector3f()
  vel:x(SPEED * math.cos(angle))
  vel:y(SPEED * math.sin(angle))

  vehicle:set_target_posvel_NED(pos, vel)
  return update, 50
end

gcs:send_text(6, "Circle script loaded")
return update()
