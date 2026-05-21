# Image Replacement Guide

To replace the current placeholder images with your actual property photos, follow these steps in `index.html`.

## 1. Hero Background
Find the `<img>` tag inside the `<section id="hero">`.
Replace the `src` attribute with your main wide-angle photo URL:
```html
<img src="your-image-url.jpg" alt="Panoramic view of Lake Garda from Gargnano" ...>
```

## 2. About Section Photos
Find the two `<img>` tags inside `<section id="about">`.
- The first one is an interior detail.
- The second one is a view from the balcony.

## 3. Photo Gallery
The gallery uses a grid of 6 images. For each item, update both the `onclick` function (for the lightbox) and the `src` attribute:
```html
<div class="group ..." onclick="openLightbox('your-full-size-image.jpg')">
    <img src="your-thumbnail-image.jpg" alt="..." ...>
</div>
```

## Tips for Best Results:
- **Optimization:** Use compressed `.jpg` or `.webp` files to ensure fast loading times.
- **Resolution:**
    - Hero: ~2000px wide.
    - Gallery: ~800px for thumbnails, ~1600px for lightbox view.
- **Naming:** Give your files descriptive names (e.g., `bedroom-view.jpg`) before uploading.
