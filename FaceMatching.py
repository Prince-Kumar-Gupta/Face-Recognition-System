#Install all the libraries by pip install <library_name> on terminal
import mediapipe as mp
import cv2
face=cv2.CascadeClassifier(r"D:\haarcascade_frontalface_default.xml")
BaseOptions = mp.tasks.BaseOptions
ImageEmbedder = mp.tasks.vision.ImageEmbedder
ImageEmbedderOptions = mp.tasks.vision.ImageEmbedderOptions
VisionRunningMode = mp.tasks.vision.RunningMode
options = ImageEmbedderOptions(
    base_options=BaseOptions(model_asset_path=r"d:\mobilenet_v3_small.tflite"),
    running_mode=VisionRunningMode.IMAGE,
    l2_normalize=True,
    quantize=True,)
t=ImageEmbedder.create_from_options(options)
mp_image=[]
#Drop image path in img and img2
img=cv2.imread(r"xyz.jpg",1)
img2=cv2.imread(r"abc.jpg",1)
name=["Payal","Prince"]
img3=cv2.cvtColor(img2,cv2.COLOR_BGR2GRAY)
ref=face.detectMultiScale(img3,1.1,10)
a=ref[0]
img2=img2[a[1]:a[1]+a[3],a[0]:a[0]+a[2]]
img2=cv2.cvtColor(img2,cv2.COLOR_BGR2RGB)
mp_image.append(mp.Image(image_format=mp.ImageFormat.SRGB, data=img2))

img1=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
ref=face.detectMultiScale(img1,1.1,10)
a=ref[0]
img=img[a[1]:a[1]+a[3],a[0]:a[0]+a[2]]
img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
mp_image.append(mp.Image(image_format=mp.ImageFormat.SRGB, data=img))
cam=cv2.VideoCapture(0)
with t as embedder:
    ref_result=[]
    for mp_i in mp_image:
      ref_result.append(embedder.embed(mp_i))
    while True:
        ret,frame=cam.read()
        frame=cv2.flip(frame,1)
        if(ret==False):
            break
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        detect=face.detectMultiScale(gray,1.1,10)
        for (x,y,w,h) in detect:
            face_crop = frame[y : y + h, x : x + w]
            rgb_crop = cv2.cvtColor(face_crop, cv2.COLOR_BGR2RGB)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0),2)
            mp_crop = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_crop)
            crop_result = embedder.embed(mp_crop)
            scores=[]
            ik=0
            for ref_r in ref_result:
                scores.append(ImageEmbedder.cosine_similarity(ref_r.embeddings[0], crop_result.embeddings[0]))
            best_score = max(scores)
            best_index = scores.index(best_score)

            label = name[best_index] if best_score >= 0.6 else "UNKNOWN"
            cv2.putText(frame, f"{label}", (x, y - 20), cv2.FONT_HERSHEY_COMPLEX, 1.0, (255, 0, 0), 1)
        cv2.imshow("WebCam",frame)
        if(cv2.waitKey(1)&0xFF==ord('q')):
            break
cam.release()
cv2.destroyAllWindows()
