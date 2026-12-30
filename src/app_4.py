import cv2
import mediapipe as mp
import pygame
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


# اتصال به صدای سیستم
devices = AudioUtilities.GetSpeakers()#khoroji seda ro peyda kon va bezaresh to devices

volume = devices.EndpointVolume#emkan dastresi be tanzimat seday hamon dastgah
#devices khod dastgah seda ast  vali  volum bakhshi azon dastgah seda ast ke bahash mitonim seda ro tanzim konim

mp_hand = mp.solutions.hands
hands = mp_hand.Hands()

draw_utils = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

pygame.mixer.init()
pygame.mixer.music.load("./music/shamrain_-_sound_of_snow.mp3")

while True:

    success, frame = cap.read()

    if not success:
        break

    finger_count = 0
    finger_tip = [8, 12, 16]
    finger_count_1 = 0


    frame = cv2.flip(frame, 1)#baraks kardan tasvir

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(frameRGB)#tashkhis hand

    if result.multi_hand_landmarks:

        for hand in result.multi_hand_landmarks:

            draw_utils.draw_landmarks(
                frame,
                hand,
                mp_hand.HAND_CONNECTIONS
            )#keshidan landmark ha va connection onha be ham digar

            landmark = hand.landmark
            for item in finger_tip:
                if landmark[item].y < landmark[item - 2].y:
                    finger_count += 1
            if landmark[20].y > landmark[18].y and landmark[4].x > landmark[2].x:
                finger_count_1 += 1
            if finger_count_1 == 1 and finger_count == 3:
                if not pygame.mixer.music.get_busy():
                    pygame.mixer.music.play()
            
            # موقعیت افقی دست
            hand_x = landmark[9].x

            # تبدیل موقعیت دست به میزان صدا
            volume_level = max(0.0, min(1.0, hand_x))
            volume_level = float(volume_level)

            # تنظیم صدای سیستم
            volume.SetMasterVolumeLevelScalar(
                volume_level, None
            )

            # نمایش درصد صدا
            volume_percent = int(volume_level * 100)

            cv2.putText(
                frame,
                f"Volume: {volume_percent}%",
                (50, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

    cv2.imshow("WebCam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()