"""Unit tests for PlateDetector coordinate remapping (no model weights needed)."""
import pytest


def test_coordinate_remapping():
    """Verify that plate bbox is shifted by crop_offset correctly."""
    # Patch YOLO so no weights file is needed
    import types
    import sys

    fake_box = types.SimpleNamespace(
        conf=[0.9],
        xyxy=[[10, 20, 80, 40]],
    )
    fake_results = types.SimpleNamespace(boxes=[fake_box])
    fake_model = types.SimpleNamespace(__call__=lambda self, img, verbose=False: [fake_results])

    import unittest.mock as mock
    from pathlib import Path

    with mock.patch("pathlib.Path.exists", return_value=True), \
         mock.patch("ultralytics.YOLO", return_value=lambda img, verbose=False: [fake_results]):
        from pipeline.detection.plate_detector import PlateDetector
        detector = PlateDetector.__new__(PlateDetector)
        detector._model = lambda img, verbose=False: [fake_results]

    from PIL import Image
    import numpy as np

    blank_crop = Image.fromarray(np.zeros((100, 100, 3), dtype=np.uint8))
    results = detector.detect(blank_crop, crop_offset=(100, 200), conf_threshold=0.5)

    assert len(results) == 1
    x1, y1, x2, y2, conf = results[0]
    assert x1 == 110
    assert y1 == 220
    assert x2 == 180
    assert y2 == 240
    assert abs(conf - 0.9) < 1e-6
