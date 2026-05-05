"""Unit tests for CarDetector — no real model weights needed for the blank-image test."""
import numpy as np
import pytest
from PIL import Image


def test_car_detector_blank_image_returns_empty():
    from pipeline.detection.car_detector import CarDetector

    detector = CarDetector()
    blank = Image.fromarray(np.zeros((640, 640, 3), dtype=np.uint8))
    results = detector.detect(blank, conf_threshold=0.4)
    assert results == [], f"Expected empty list, got {results}"
