from src.models.bounding_box import BoundingBox


invalid_box = BoundingBox(
    left=0.9,
    top=0.4,
    width=0.3,
    height=0.1
)

print(invalid_box)