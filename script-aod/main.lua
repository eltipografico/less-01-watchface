-- ETG Minimal 10: always-on display, hours and minutes only.
-- No permissions, persistence, network, event hooks or touch targets.
local lvgl = require("lvgl")
local dataman = require("dataman")
local dir = SCRIPT_PATH or "/"
local root = lvgl.Object(nil, {w=336,h=480,bg_opa=lvgl.OPA(0),border_width=0,pad_all=0})
root:clear_flag(lvgl.FLAG.SCROLLABLE)
root:clear_flag(lvgl.FLAG.CLICKABLE)
root:add_flag(lvgl.FLAG.EVENT_BUBBLE)
local function hand(file,w,h)
  local o=root:Image{src=dir..file}
  o:set{x=168-w//2,y=240-h//2,w=w,h=h}
  o:add_flag(lvgl.FLAG.EVENT_BUBBLE)
  o:clear_flag(lvgl.FLAG.CLICKABLE)
  return o
end
local hour=hand("hour.png",16,174)
local minute=hand("minute.png",16,250)
local pin=hand("pin.png",24,24)
local h,m=0,0
local function update_hour()
  hour:set{angle=(h%12)*300+m*5}
end
local function update_minute()
  minute:set{angle=m*60}
  update_hour()
end
local function sub(name,o,fn)
  dataman.subscribe(name,o,function(_,v)
    if type(v)=="number" then fn(v//256) end
  end)
end
sub("timeHour",hour,function(v) h=v%24;update_hour() end)
sub("timeMinute",minute,function(v) m=v%60;update_minute() end)
