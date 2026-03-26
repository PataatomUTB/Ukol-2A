#Magician
import time

# dType.SetPTPJumpParams(api, jumpHeight, zLimit, isQueued=0)
centerX = 258
centerY = -47   

dType.SetPTPCmd(api, 1, centerX, centerY, 60, 0)

for x in range(4):
	z_plus = x * 30
	posunY = 27 * x

	
	dType.SetPTPCmd(api, 1, centerX, centerY, 60, 1)  # CENTER
	dType.SetPTPCmd(api, 1, 280, -11+posunY, 60, 1) # NAD KOSTKU

	dType.SetPTPCmd(api, 1, 280, -11+posunY, -50, 1) # NA KOSTKU
	time.sleep(2) 
	dType.SetEndEffectorSuctionCup(api, 1, 1, 1)
	time.sleep(2)
	dType.SetPTPCmd(api, 1, 280, -11+posunY, 60, 1) # NAD KOSTKU 
	
	
	dType.SetPTPCmd(api, 1, 320, 0, 60, 1) # NAD PLACE POS
	dType.SetPTPCmd(api, 1, 320, 0, -48+z_plus, 1)	# POLOZI KOSTKU
	dType.SetEndEffectorSuctionCup(api, 1, 0, 1)
	time.sleep(3)
	dType.SetPTPCmd(api, 1, 320, 0, 60, 1) # NAD PLACE POS



