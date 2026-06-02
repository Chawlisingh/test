#Bug 1 — Variable aur Print
#vehicle_count = 15
#green_time = 10 + vehiclecount * 2
#print('Green time:', green_time)

 #solution :
#vehicle_count = 15
#green_time = 10 + vehicle_count * 2
#print('Green time:', green_time)

# Bug 2 — if condition
#signal_state = 'GREEN'
#if signal_state = 'GREEN':
#print('Gaadiyaan chal sakti hain!')
#else:
#print('Ruko!')

#solution : 
#signal_state = 'GREEN'

#if signal_state == 'GREEN':
   # print('Gaadiyaan chal sakti hain!')
#else:
   # print('Ruko!')

# Bug 3 
#lanes = ['North', 'South', 'East', 'West']
#for lane in lanes
#print('Lane:', lane)

#solution :
#lanes = ['North', 'South', 'East', 'West']

#for lane in lanes:
  #  print('Lane:', lane)

#Bug 4 — OpenCV
#import cv2
#img = cv2.imread('traffic.jpg')
#cv2.imshow('Traffic', img)
#cv2.destroyAllWindows()

#solution :
#import cv2

#img = cv2.imread('traffic.jpg')

#cv2.imshow('Traffic', img)
#cv2.waitKey(0)         
#cv2.destroyAllWindows()

#Bug 5 — YOLO Detection
#from ultralytics import YOLO
#import cv2
#model = YOLO('yolov8n.pt')
#img = cv2.imread('traffic.jpg')
#results = model(img)

#solution :
#