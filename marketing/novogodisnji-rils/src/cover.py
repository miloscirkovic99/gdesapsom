"""Cover: the title with the side-eye, camera pulled back so that the 3:4 grid crop has air around the words."""
import sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paperlib import *
import s0
reset(); s0.setup(); s0.pose_at(12)
cam = bpy.data.objects['cam']
cam.data.angle = 2 * math.atan(9.6 / .925 / CAM_H)
bpy.context.view_layer.update()
render(sys.argv[1], 100, int(sys.argv[2]), 4)
