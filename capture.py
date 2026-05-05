import cv2
cap = cv2.VideoVCapture(0)
if not cap.isOpened():
    print("Cannot open camera.")
    exit()
    print("press SPACE to capture images...")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Can't receive frame (stream end?). Exiting...")
            break 
        cv2.imshow("Camera", frame)
        key = cv2.waitKey(1)
        if key % 256 == 32:  # SPACE key
            img_name = "sample.jpg"
            cv2.imwrite(img_name, frame)
            print(f"{img_name}saved!.")
            break
        elif key % 256 == 27:  # ESC key    
            print("Escape hit, closing...")
            break
cap.release()
cv2.destroyAllWindows()