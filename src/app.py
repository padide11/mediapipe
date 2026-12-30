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

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)#فریم رو از حالت oprncvتبدیل کن به BGR یعنی تبدیلش به حالت نرمال
    result = hands.process(frameRGB)#حالا پردازشش کن که ببینه اصلا دستی تشخیص میده یانه یه لیست  تشکیل میده

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:#به ازای هر دست اجرا بشه
            
            draw_utils.draw_landmarks(frame, hand, mp_hand.HAND_CONNECTIONS)#پردازش روی RGB انجام میشه و بعد دوباره opencv نمایش داده میشه

    cv2.imshow("WebCam", frame)#پنجره
    cv2.waitKey(1)#تصویر رو هر یه ثانیه یبار رفرش کن

cap.release()#رها کردن منبع
cv2.destroyAllWindows()#همه پنجره هارا ببند