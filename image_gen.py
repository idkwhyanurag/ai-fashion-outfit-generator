# def generate_outfit_images(fashion_brief: str, n: int = 3):
#     """
#     MOCK image generator.
#     Returns placeholder image URLs representing outfit designs.
#     """

#     # Using placeholder images to simulate generated outfits
#     placeholder_images = [
#         "https://via.placeholder.com/512x512.png?text=Outfit+Design+1",
#         "https://via.placeholder.com/512x512.png?text=Outfit+Design+2",
#         "https://via.placeholder.com/512x512.png?text=Outfit+Design+3",
#     ]

#     return placeholder_images[:n]

def generate_outfit_images(fashion_brief: str, n: int = 3):
    return [
        "assets/outfit1.png",
        "assets/outfit2.png",
        "assets/outfit3.png",
    ][:n]
