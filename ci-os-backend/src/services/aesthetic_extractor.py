import cv2
import numpy as np

try:
    from transformers import CLIPProcessor, CLIPModel
    from PIL import Image
    import torch
    HAS_CV_DEPS = True
except ImportError:
    HAS_CV_DEPS = False

class AestheticExtractor:
    """
    Offline-First Psycho-Aesthetic Feature Extractor.
    Uses OpenCV to sample video frames and a localized CLIP model to extract 
    visual feature vectors (The Deep Taste Fingerprint).
    """
    def __init__(self, model_name="openai/clip-vit-base-patch32"):
        if not HAS_CV_DEPS:
            print("⚠️ Warning: transformers/torch not installed. Extractor will run in mock mode.")
            self.model = None
            return
            
        print(f"🧠 Loading Local Vision Model: {model_name}...")
        try:
            self.model = CLIPModel.from_pretrained(model_name)
            self.processor = CLIPProcessor.from_pretrained(model_name)
        except Exception as e:
            print(f"⚠️ Model load failed (offline mode or missing weights): {e}")
            self.model = None

    def extract_from_video(self, video_path: str, num_frames=5) -> list[float]:
        """
        Samples frames from a video and extracts structural aesthetic features.
        Returns a high-dimensional vector representing the 'Taste Fingerprint'.
        """
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise ValueError(f"Cannot open video file: {video_path}")

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total_frames == 0:
            return np.random.rand(512).tolist()

        frame_indices = np.linspace(0, total_frames - 1, num_frames, dtype=int)
        
        frames = []
        for idx in frame_indices:
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
            ret, frame = cap.read()
            if ret:
                # Convert BGR (OpenCV) to RGB (PIL)
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frames.append(Image.fromarray(rgb_frame))
        
        cap.release()

        if not self.model or not frames:
            # Return dummy vector if running in offline simulation mode without weights
            print("⚠️ Returning simulated 512-D vector due to missing model or frames.")
            return np.random.rand(512).tolist()

        # Process frames through CLIP
        inputs = self.processor(images=frames, return_tensors="pt")
        with torch.no_grad():
            image_features = self.model.get_image_features(**inputs)
            
        # Average the features across sampled frames to create the final aesthetic fingerprint
        mean_vector = torch.mean(image_features, dim=0)
        
        # Normalize the vector
        mean_vector = mean_vector / mean_vector.norm(p=2, dim=-1, keepdim=True)
        return mean_vector.tolist()

if __name__ == "__main__":
    print("🎬 Initializing Psycho-Aesthetic Extractor Module...")
    extractor = AestheticExtractor()
    print("✅ Extractor Ready. Waiting for local video inputs.")
