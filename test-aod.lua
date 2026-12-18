-- Host-only mock: tests clock callback maths and initial image locations, not on-band rendering.
local objects, callbacks={},{}
local function obj(props)
  local o=props or {}
  function o:set(p) for k,v in pairs(p) do self[k]=v end end
  function o:clear_flag(_) end
  function o:add_flag(_) end
  function o:Image(p) local image=obj(p);objects[#objects+1]=image;return image end
  return o
end
package.preload.lvgl=function()return {Object=function(_,p)return obj(p)end,OPA=function(x)return x end,FLAG={SCROLLABLE=1,CLICKABLE=2,EVENT_BUBBLE=3}}end
package.preload.dataman=function()return {subscribe=function(key,o,fn)callbacks[key]=function(v)fn(o,v*256)end end}end
SCRIPT_PATH="/"
dofile(arg[1] or "script-aod/main.lua")
assert(#objects==3)
assert(callbacks.timeSecond==nil)
for i,o in ipairs(objects) do assert(o.x+o.w/2==168 and o.y+o.h/2==240) end
callbacks.timeHour(10);callbacks.timeMinute(10)
assert(objects[1].angle==3050 and objects[2].angle==600)
callbacks.timeHour(23);callbacks.timeMinute(59)
assert(objects[1].angle==3595 and objects[2].angle==3540)
callbacks.timeHour(0);callbacks.timeMinute(0)
assert(objects[1].angle==0 and objects[2].angle==0)
print("OK: two dynamic hands, centred pivots, 10:10 and midnight rollover, no seconds subscription")
