class VehicleCounter:
    def __init__(self):
        # Determine where the "finish line" is. 
        # Vehicles are counted only when they cross this Y-coordinate.
        self.line_y = 400  # Adjusted for standard video height
        
        self.counted_ids = set()
        self.counts = {
            "car": 0,
            "motorbike": 0,
            "bus": 0,
            "truck": 0
        }

    def count(self, tracked_objects):
        for obj in tracked_objects:
            # Unpack the list from tracker.py
            # Format: [x1, y1, x2, y2, id, class_name]
            x1, y1, x2, y2, obj_id, cls_name = obj
            
            # Calculate center Y point
            cy = (y1 + y2) // 2

            # LOGIC: If vehicle crosses the line (goes below line_y) AND hasn't been counted yet
            if cy > self.line_y and obj_id not in self.counted_ids:
                
                # Check if the class is valid (ignoring 'person' etc if they appear)
                if cls_name in self.counts:
                    self.counts[cls_name] += 1
                    self.counted_ids.add(obj_id)

        return self.counts