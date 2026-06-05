# Boutique Rental Website - Viale degli Alpini 12

This is a premium, bilingual (Italian/English) one-page website designed for a private apartment rental in Toscolano Maderno, Lake Garda.

## Features
- **Contemporary Mediterranean Design**: Sophisticated color palette (terracotta, sage, navy) and elegant typography.
- **Bilingual (IT/EN)**: Built-in language toggle that updates all content seamlessly.
- **Fully Responsive**: Mobile-first approach, optimized for all screen sizes.
- **Interactive Gallery**: Modern lightbox for viewing high-quality images.
- **Location Integration**: Embedded Google Map pinned to Viale degli Alpini 12.
- **Contact & Conversion**: Direct links for Email, Phone, and WhatsApp, plus a integrated contact form.
- **SEO Optimized**: Includes meta tags, ARIA labels, and descriptive alt tags.

## Customization Guide

### 1. Replacing Placeholder Images
The website currently uses high-quality Unsplash placeholders. To use your own photos:
- Upload your images to an `images/` folder or a hosting service.
- In `index.html`, find the `<img>` tags and the `openLightbox()` function calls.
- Update the `src` attributes and URLs with your image paths.
- **Tip**: For the Hero background, use a wide-angle landscape shot (approx. 2000px wide). For the gallery, use images around 1200px wide for optimal performance.

### 2. Updating Contact Information
Search for the following details in `index.html` to update them:
- **Email**: `marinustegernsee2000@yahoo.de`
- **Phone/WhatsApp**: `+49 170 8704697`
- Update both the display text and the `href` links (`mailto:`, `tel:`, and `wa.me`).

### 3. Adjusting the Map Pin
The Google Map is currently embedded using an address search for "Viale degli Alpini 12, Toscolano Maderno".
- If you need a more precise pin, go to Google Maps, find the exact location, click "Share" -> "Embed a map", and copy the `src` URL into the `<iframe>` tag in the Location section.

## Technical Stack
- **Framework**: Tailwind CSS (via CDN)
- **Icons**: Font Awesome 6.5.1
- **Fonts**: Google Fonts (Playfair Display, Montserrat)
- **Verification**: Playwright (for automated UI/UX testing)

## Testing
To run the automated verification script:
```bash
python3 verify_site.py
```
Screenshots and videos will be generated in the `/home/jules/verification/` directory.
