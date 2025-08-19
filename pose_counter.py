import mediapipe as mp
import numpy as np
import cv2


mp_drawings = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

count = 0
# stage = None #determine hand position hands up or down
left_stage = None
right_stage = None

def calculate_angle(point1 , point2 , point3) :
    point1 = np.array(point1)
    point2 = np.array(point2)
    point3 = np.array(point3)

    radians = np.arctan2(point3[1] - point2[1] , point3[0] -point2[0]) - np.arctan2(point1[1] - point2[1] , point1[0] - point2[0])

    degree = np.abs(radians*180.0 / np.pi)

    if degree > 180.0 :
        degree = 360 - degree
    return degree

# ---------------------------------
#Video Feed
cap = cv2.VideoCapture(0)
with mp_pose.Pose(min_detection_confidence = 0.5 , min_tracking_confidence = 0.5) as pose:
    while cap.isOpened() :

        ret , frame = cap.read() #ret is return var , not of our use

        #converting image to rgb
        image = cv2.cvtColor(frame , cv2.COLOR_BGR2RGB)
        #this makes sure that image can't be modified
        image.flags.writeable = False 

        results = pose.process(image) #making detections

        #converting image to bgr
        image.flags.writeable =  True
        image = cv2.cvtColor(image , cv2.COLOR_RGB2BGR)

        #extracting landmarks(x ,y and z coordinates of 33 diffrent points)
        try :
            landmarks = results.pose_landmarks.landmark

             #right hand 
            shoulder_right = [landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x, landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y]
            elbow_right = [landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].x, landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].y]
            wrist_right = [landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].x, landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].y]
            
            angle_right = calculate_angle(shoulder_right, elbow_right, wrist_right)

            if angle_right > 160:
                right_stage = "down"
            if angle_right < 30 and right_stage == 'down':
                right_stage = "up"
                count += 1
            
            # left hand 
            shoulder_left = [landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x, landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
            elbow_left = [landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].x, landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
            wrist_left = [landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].x, landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].y]
            
            angle_left = calculate_angle(shoulder_left, elbow_left, wrist_left)
            
            if angle_left > 160:
                left_stage = "down"
            if angle_left < 30 and left_stage == 'down':
                left_stage = "up"
                count += 1

           
        except : 
            pass

        #to show counter on the screen
        cv2.rectangle(image , (0,0) , (255 , 73) , (245 , 117 , 16) , -1)

        cv2.putText(image , 'Reps' , (15,12) ,
        cv2.FONT_HERSHEY_SIMPLEX , 0.5 , (0,0,0) , 1 , cv2.LINE_AA)
        cv2.putText(image , str(count) , (10,60) ,
        cv2.FONT_HERSHEY_SIMPLEX , 2 , (255,255,255) , 2 , cv2.LINE_AA)

        # cv2.putText(image , 'Stage' , (65,12) ,
        # cv2.FONT_HERSHEY_SIMPLEX , 0.5 , (0,0,0) , 1 , cv2.LINE_AA)
        # cv2.putText(image , stage , (60,60) ,
        # cv2.FONT_HERSHEY_SIMPLEX , 2 , (255,255,255) , 2 , cv2.LINE_AA)


        #landmarks = points , connection = edges betn points
        mp_drawings.draw_landmarks(image , results.pose_landmarks , mp_pose.POSE_CONNECTIONS)

        cv2.imshow('Video Feed ' , image)
        

        if cv2.waitKey(10) & 0xFF == ord('q') :
            break

    cap.release()
    cv2.destroyAllWindows()
#-------------------------------------



# ------------------------------
# print(landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value])
# print(mp_pose.PoseLandmark.LEFT_SHOULDER.value) #returns respective index
# x: 0.811493695
# y: 0.931245863
# z: -0.293180823
# visibility: 0.996330142
#-------------------------------








