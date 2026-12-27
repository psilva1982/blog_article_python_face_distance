from importlib.util import find_spec
from pathlib import Path

import dlib
import numpy as np
from PIL import Image, ImageOps

MODELS = Path(find_spec("face_recognition_models").submodule_search_locations[0]) / "models"
MAX_SIDE = 1600

detect_faces = dlib.get_frontal_face_detector()
find_landmarks = dlib.shape_predictor(str(MODELS / "shape_predictor_5_face_landmarks.dat"))
encoder = dlib.face_recognition_model_v1(str(MODELS / "dlib_face_recognition_resnet_model_v1.dat"))


def crop(photo: str | Path) -> np.ndarray:
    with Image.open(photo) as image:
        upright = ImageOps.exif_transpose(image).convert("RGB")
    upright.thumbnail((MAX_SIDE, MAX_SIDE))
    pixels = np.array(upright)

    faces = detect_faces(pixels, 1)
    if len(faces) != 1:
        raise ValueError(f"Expected exactly one face in {photo}, found {len(faces)}")
    return dlib.get_face_chip(pixels, find_landmarks(pixels, faces[0]))


def describe(face: np.ndarray) -> list[float]:
    return list(encoder.compute_face_descriptor(face))
