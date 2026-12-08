#!/usr/bin/env python3
"""Standalone OpenCV script to capture frames from a camera device to disk."""

from pathlib import Path
import re
import time

import cv2


_FRAME_RE = re.compile(r'^frame_(\d+)\.jpg$')


def _next_frame_index(output_dir: Path) -> int:
    """Return the next unused frame index in output_dir."""
    max_idx = -1
    for entry in output_dir.iterdir():
        if entry.is_file():
            match = _FRAME_RE.match(entry.name)
            if match:
                max_idx = max(max_idx, int(match.group(1)))
    return max_idx + 1


def main() -> None:
    """Capture frames from video device 0 and write JPEGs to captured_frames."""
    output_dir = Path('captured_frames')
    output_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError(
            'Could not open video capture device 0. '
            'Check that a camera is connected and not already in use by camera_node.'
        )

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    try:
        frame_idx = _next_frame_index(output_dir)
        while True:
            ret, frame = cap.read()
            if not ret:
                print('Warning: failed to read frame from camera.')
                time.sleep(0.1)
                continue

            filename = output_dir / f'frame_{frame_idx:06d}.jpg'
            if not cv2.imwrite(str(filename), frame):
                print(f'Warning: failed to write {filename}')
            else:
                print(f'Saved {filename}')
                frame_idx += 1

            time.sleep(0.5)
    except KeyboardInterrupt:
        print('\nStopped image capture.')
    finally:
        cap.release()


if __name__ == '__main__':
    main()
