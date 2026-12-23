"""Synthetic COCO skeletons using the same Results class as YOLO11."""
import numpy as np
import torch
from ultralytics.engine.results import Results

from vision.pose_service_node import suppress_duplicate_poses


def sample(offset, partial=False):
    points = np.array([[100 + offset + 8*(i % 2), 20 + 9*i, 0.9]
                       for i in range(17)], dtype=np.float32)
    if partial:
        points[11:, 2] = 0.05
    box = [65+offset, 10, 145+offset, 120 if partial else 190,
           0.92 if partial else 0.77, 0]
    return box, points


def make_result(*samples):
    return Results(np.zeros((240, 320, 3), np.uint8), path='test', names={0: 'person'},
                   boxes=torch.tensor([s[0] for s in samples], dtype=torch.float32).reshape(-1, 6),
                   keypoints=torch.from_numpy(np.array([s[1] for s in samples], np.float32).reshape(-1, 17, 3)))


def test_keep_full_body_over_partial():
    raw = make_result(sample(2, True), sample(0))
    kept = suppress_duplicate_poses(raw, 0.75)
    assert len(kept) == len(kept.keypoints) == 1
    assert kept.keypoints.conf[0, 16] > 0.8
    assert kept.plot(boxes=False).any()
    assert len(suppress_duplicate_poses(raw, 0)) == 2


def test_two_people_with_overlapping_boxes():
    raw = make_result(sample(0), sample(22), sample(2, True))
    assert len(suppress_duplicate_poses(raw, 0.75)) == 2


def test_insufficient_evidence():
    box, points = sample(0)
    points[5:, 2] = 0
    assert len(suppress_duplicate_poses(make_result(sample(0), (box, points)), 0.75)) == 2


def test_empty_and_single():
    for raw in (make_result(), make_result(sample(0))):
        assert suppress_duplicate_poses(raw, 0.75) is raw
