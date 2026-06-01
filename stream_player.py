import cv2
import os
import sys

DEFAULT_URL = "https://canliyayin.bursa.bel.tr/cdnlive/egitim_700.stream/chunklist_w581143460.m3u8"

STREAM_URL = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL

os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = (
    "protocol_whitelist;file,crypto,data,http,https,tcp,tls,hls|"
    "timeout;10000000"
)

print(f"Connecting: {STREAM_URL}")
cap = cv2.VideoCapture(STREAM_URL, cv2.CAP_FFMPEG)
if not cap.isOpened():
    print("Stream açılamadı. Wowza session token'ı süresi dolmuş olabilir.")
    print("Tarayıcıdan güncel chunklist URL'ini kopyalayıp argüman olarak verin:")
    print("  python stream_player.py <yeni_url>")
    sys.exit(1)

print("Canlı yayın başladı. Çıkmak için 'q' tuşuna basın.")
while True:
    ret, frame = cap.read()
    if not ret:
        print("Frame alınamadı, yeniden bağlanılıyor...")
        cap.open(STREAM_URL)
        continue

    cv2.imshow("Bursa Belediyesi Canlı Yayın", frame)
    if cv2.waitKey(33) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
