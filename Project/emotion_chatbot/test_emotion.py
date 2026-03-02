from emotion_detector import detect_emotion

text = "I feel very anxious and stressed today"
emotion, score = detect_emotion(text)

print("Emotion:", emotion)
print("Confidence:", score)
