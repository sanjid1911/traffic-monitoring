import math

class Tracker:
    def __init__(self):
        # Store the center positions of the objects
        self.center_points = {}
        # Keep the count of the IDs
        # each time a new object id detected, the count will increase by one
        self.id_count = 0

    def update(self, detections):
        # Objects boxes and ids
        objects_bbs_ids = []

        # Get center point of new object
        for det in detections:
            x1, y1, x2, y2 = det["bbox"]
            cls_name = det["class"]
            
            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            # Find if object is already detected
            same_object_detected = False
            for id, pt in self.center_points.items():
                dist = math.hypot(cx - pt[0], cy - pt[1])

                # If distance is small, it's the same object
                if dist < 50:
                    self.center_points[id] = (cx, cy)
                    # format: [x1, y1, x2, y2, id, class_name]
                    objects_bbs_ids.append([x1, y1, x2, y2, id, cls_name])
                    same_object_detected = True
                    break

            # New object detection
            if not same_object_detected:
                self.center_points[self.id_count] = (cx, cy)
                objects_bbs_ids.append([x1, y1, x2, y2, self.id_count, cls_name])
                self.id_count += 1

        # Clean up dictionary by removing IDs not used
        new_center_points = {}
        for obj_bb_id in objects_bbs_ids:
            _, _, _, _, object_id, _ = obj_bb_id
            center = self.center_points[object_id]
            new_center_points[object_id] = center

        self.center_points = new_center_points.copy()
        return objects_bbs_ids