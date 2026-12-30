import cv2
import mediapipe as mp

mp_hand = mp.solutions.hands#میخواییم از مازول هند استفاده کنیم
hands = mp_hand.Hands()#تعداد دست میتونیم تایین کنیم ولی دیفالتش رو 2 است
draw_utils = mp.solutions.drawing_utils# برای رسم لندمارکها روی تصویر

cap = cv2.VideoCapture(0)#شاید ما چندتا دوربین داشته باشیم میگه از دوربین اولی تصویر بگیر

while True:
    success, frame = cap.read()

    if not success:
        break

    finger_count = 0
    finger_tip = [8, 12]
    finger_tip_2 = [16, 20]
    finger_count_2 = 0

    
    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)#فریم رو از حالت oprncvتبدیل کن به BGR یعنی تبدیلش به حالت نرمال
    result = hands.process(frameRGB)#حالا پردازشش کن که ببینه اصلا دستی تشخیص میده یانه یه لیست  تشکیل میده

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:#به ازای هر دست اجرا بشه
            
            #draw_utils.draw_landmarks(frame, hand, mp_hand.HAND_CONNECTIONS)#پردازش روی RGB انجام میشه و بعد دوباره opencv نمایش داده میشه
            landmark = hand.landmark #مختصات لندمارک های یک دست تو این قرار میگیره

            for item in finger_tip:
                if landmark[item].y < landmark[item-2].y:#12y < 10y
                    finger_count += 1
            for item in finger_tip_2:
                if landmark[item].y > landmark[item-2].y:
                    finger_count_2 += 1

            if landmark[4].x > landmark[2].x:#4x < 2x
                finger_count_2 += 1

            if finger_count == 2 and finger_count_2 == 3:
                filename = "./images/test_victory.png"
                cv2.imwrite(filename, frame)#screenShot adress ham to filename
                cv2.putText(frame, "Victori", (50, 100), 
                                cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 3)

    
#avali mige ro tasvir frame 2 matni ke roosh miad 3 mokhtasat 4 font 5 andaze font
#6 rang chon dovomie mishe sabz 7 zekhamat

    
    cv2.imshow("WebCam", frame)#پنجره
    cv2.waitKey(1)#تصویر رو هر یه ثانیه یبار رفرش کن

cap.release()#رها کردن منبع
cv2.destroyAllWindows()#همه پنجره هارا ببند