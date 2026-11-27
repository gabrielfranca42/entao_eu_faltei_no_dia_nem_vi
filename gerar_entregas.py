import os
import cv2
import numpy as np

os.makedirs("entregas", exist_ok=True)


def gerar_atividade1(nome_arquivo, objetos):
    img = np.full((360, 640, 3), 210, dtype=np.uint8)
    cv2.rectangle(img, (0, 260), (640, 360), (180, 180, 180), -1)

    for tipo, (x1, y1, x2, y2), cor in objetos:
        cv2.rectangle(img, (x1, y1), (x2, y2), cor, -1)
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 200, 0), 2)
        cv2.putText(img, tipo, (x1, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 180, 0), 2)

    cv2.imwrite(os.path.join("entregas", nome_arquivo), img)


def gerar_atividade2(nome_arquivo, deslocamento=0):
    img = np.full((360, 640, 3), 245, dtype=np.uint8)
    # Folha verde
    cv2.ellipse(img, (320, 180), (200, 95), 0, 0, 360, (60, 150, 60), -1)
    # Área amarelada/danificada
    pts = np.array([
        [240 + deslocamento, 150],
        [310 + deslocamento, 125],
        [380 + deslocamento, 165],
        [360 + deslocamento, 215],
        [265 + deslocamento, 210],
    ], np.int32)
    cv2.fillPoly(img, [pts], (60, 210, 230))
    cv2.polylines(img, [pts], True, (0, 0, 255), 2)
    cv2.putText(img, "area_danificada", (230 + deslocamento, 115), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    cv2.imwrite(os.path.join("entregas", nome_arquivo), img)


gerar_atividade1("atividade1_anotada_1.jpg", [
    ("garrafa", (110, 210, 190, 310), (230, 160, 80)),
    ("lata", (410, 240, 480, 310), (60, 60, 210)),
])
gerar_atividade1("atividade1_anotada_2.jpg", [
    ("lata", (180, 235, 250, 305), (60, 60, 210)),
    ("garrafa", (360, 200, 440, 315), (230, 160, 80)),
])
gerar_atividade2("atividade2_segmentada_1.jpg", deslocamento=0)
gerar_atividade2("atividade2_segmentada_2.jpg", deslocamento=25)

print("Imagens de entrega geradas em entregas/")

