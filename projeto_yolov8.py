import cv2
from ultralytics import YOLO

# Carrega o modelo
model = YOLO("yolov8n.pt")

# Classe 'person' no COCO dataset = 0
PERSON_CLASS_ID = 0

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Erro ao acessar webcam")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Executa detecção
    results = model(frame, stream=True)

    person_count = 0

    for r in results:
        boxes = r.boxes

        for box in boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            # Filtro de pessoas e confiança
            if cls == PERSON_CLASS_ID and conf > 0.4:
                person_count += 1

                # Coordenadas da bounding box
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Desenha retângulo
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.putText(frame, f"Pessoa {conf:.2f}", 
                            (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 
                            0.5, (0,255,0), 2)

    cv2.putText(frame, f"Total de pessoas: {person_count}", 
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,0,255), 3)

    cv2.imshow("YOLOv8 - Contagem de Pessoas", frame)

    # Pressione 'q' para sair
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()