import cv2
import joblib

def detect_alert(image_path):
    model = joblib.load('alert_model.pkl')
    img = cv2.imread(image_path)
    img = cv2.resize(img, (64,64)).flatten()
    prediction = model.predict([img])
    return 'Alert' if prediction[0] == 1 else 'Fatigued'

if __name__ == "__main__":
    result = detect_alert('test.jpg')
    print(result)