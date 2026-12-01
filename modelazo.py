from keras.models import load_model  # TensorFlow is required for Keras to work
from PIL import Image, ImageOps  # Install pillow instead of PIL
import numpy as np


def get_class(model_path, labels_path, image_path):
    np.set_printoptions(suppress=True)
    model = load_model(model_path, compile=False)
    class_names = open(labels_path, "r", encoding="utf-8").readlines()
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
    image = Image.open(image_path).convert("RGB")

    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    image_array = np.asarray(image)

    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

    data[0] = normalized_image_array

    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence_score = prediction[0][index] * 100

    # 1. Definir un umbral mínimo de precisión (puedes ajustarlo según tus pruebas)
    CONFIDENCE_THRESHOLD = 95.0  # Si la confianza es menor al 65%, se considera desconocida

    if confidence_score < CONFIDENCE_THRESHOLD:
        return f"No estoy seguro de qué es esta imagen. La precisión estimada es muy baja ({confidence_score:.2f}%)."

    if class_name[2:].startswith("Palomas"):
      return f"ESO ES {confidence_score:.2f}% \n UNA PALOMA, DALE SEMILLAS Y PELLETS O SE MUERE AKLSFHKASDJBGK"

    elif class_name[2:].startswith("Gorriones"):
      return f"ESO ES {confidence_score:.2f}% \n UN GORRION, DALE SEMILLAS Y GRANOS O SE MUERE AKLSFHKASDJBGK"
    elif class_name[2:].startswith("Pavos Reales"):
      return f":0 ESO ES {confidence_score:.2f}% \n UN PAVO REAL, DALE GRANOS Y PIENSO PARA AVES O SE MUERE AKLSFHKASDJBGK"