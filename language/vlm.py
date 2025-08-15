"""
Enhanced scene description with intelligent reasoning.
Provides natural language descriptions and answers voice commands.
"""
import random

def describe_scene(frame, objects, ocr_data, voice_command=None):
    # Handle voice commands
    if voice_command:
        return handle_voice_command(voice_command, objects, ocr_data)
    
    # Enhanced scene description
    if not objects and not (ocr_data and ocr_data.get("raw_text")):
        return "I don't see any notable objects or text in the current view."
    
    parts = []
    
    # Enhanced object description
    if objects:
        top = objects[:5]
        labels = [o["label"] for o in top]
        
        # Count objects
        from collections import Counter
        counts = Counter(labels)
        
        # Create natural description with confidence scores
        if len(counts) == 1:
            obj_name = list(counts.keys())[0]
            count = counts[obj_name]
            # Get the highest confidence score for this object type
            max_conf = max([obj["score"] for obj in objects if obj["label"] == obj_name])
            if count == 1:
                parts.append(f"I can see a {obj_name} ({max_conf*100:.1f}% confidence)")
            else:
                parts.append(f"I can see {count} {obj_name}s (highest confidence: {max_conf*100:.1f}%)")
        else:
            obj_list = []
            for obj_type, count in counts.items():
                # Get the highest confidence score for this object type
                max_conf = max([obj["score"] for obj in objects if obj["label"] == obj_type])
                if count == 1:
                    obj_list.append(f"a {obj_type} ({max_conf*100:.1f}%)")
                else:
                    obj_list.append(f"{count} {obj_type}s (highest: {max_conf*100:.1f}%)")
            parts.append("I can see " + ", ".join(obj_list))
    
    # Add OCR text if available
    if ocr_data and ocr_data.get("raw_text"):
        text = ocr_data["raw_text"][:100].strip()
        if text:
            parts.append(f"I can also read some text that says: {text}")
    
    return ". ".join(parts) + "."

def handle_voice_command(command, objects, ocr_data):
    """Handle voice commands intelligently"""
    command = command.lower().strip()
    
    # What do you see?
    if any(word in command for word in ["see", "what", "detect", "observe", "show"]):
        return describe_scene(None, objects, ocr_data)
    
    # Count objects
    if any(word in command for word in ["count", "how many", "number"]):
        if not objects:
            return "I don't see any objects to count."
        
        from collections import Counter
        counts = Counter([obj["label"] for obj in objects])
        
        if len(counts) == 1:
            obj_name = list(counts.keys())[0]
            count = counts[obj_name]
            return f"I can see {count} {obj_name}{'s' if count > 1 else ''}."
        else:
            result = "I can see: "
            result += ", ".join([f"{count} {obj}{'s' if count > 1 else ''}" for obj, count in counts.items()])
            return result + "."
    
    # Specific object search
    for obj in objects:
        if obj["label"].lower() in command:
            return f"Yes, I can see a {obj['label']} in the current view."
    
    # Exit command
    if any(word in command for word in ["exit", "quit", "stop", "bye", "goodbye"]):
        return "Goodbye! Exiting the system."
    
    # Default response
    return "I heard your command but I'm not sure how to respond. Try asking 'what do you see' or 'count objects'."