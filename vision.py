from PIL import Image
import torch
from torchvision import models, transforms
import random

model = models.resnet18(pretrained=True)
model.eval()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

vehicle_classes = ["car", "truck", "bus", "motorbike"]

def detect_vehicle_type(image_path):
    img = Image.open(image_path).convert("RGB")
    img = transform(img).unsqueeze(0)

    with torch.no_grad():
        output = model(img)

    pred = output.argmax().item()
    return vehicle_classes[pred % len(vehicle_classes)]

def detect_damage(image_path):
    damages = ["scratch", "dent", "broken glass"]
    return [random.choice(damages)]
