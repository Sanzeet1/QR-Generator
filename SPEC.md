# QR Generator Website - Specification Document

## 1. Project Overview

**Project Name:** QR Forge  
**Project Type:** Full-stack Web Application  
**Core Functionality:** A modern QR code generator that creates QR codes for various purposes including URLs/websites, locations/GPS coordinates, product codes (EAN/UPC), vCards, and plain text.  
**Target Users:** Businesses, marketers, individuals who need quick QR code generation

---

## 2. UI/UX Specification

### Layout Structure

**Page Sections:**

- **Header:** Fixed navigation with logo and theme toggle
- **Hero Section:** Interactive QR type selector with visual cards
- **Generator Section:** Dynamic form based on selected QR type
- **Preview Section:** Real-time QR code preview with download options
- **Footer:** Minimal footer with credits

**Grid/Layout:**

- CSS Grid for main layout
- Flexbox for component alignment
- Max-width container: 1200px

**Responsive Breakpoints:**

- Mobile: < 768px (single column, stacked cards)
- Tablet: 768px - 1024px (2-column grid)
- Desktop: > 1024px (3-column card grid, side-by-side generator/preview)

### Visual Design

**Color Palette:**

- Primary Background: `#0a0a0f` (deep space black)
- Secondary Background: `#12121a` (card background)
- Accent Primary: `#00d4aa` (electric teal)
- Accent Secondary: `#7c3aed` (vivid purple)
- Accent Gradient: `linear-gradient(135deg, #00d4aa 0%, #7c3aed 100%)`
- Text Primary: `#f0f0f5` (off-white)
- Text Secondary: `#8888a0` (muted gray)
- Border Color: `#2a2a3a` (subtle border)
- Success: `#10b981` (emerald)
- Error: `#ef4444` (red)

**Typography:**

- Headings: 'Outfit', sans-serif (Google Fonts)
- Body: 'DM Sans', sans-serif (Google Fonts)
- Logo/Brand: 'Outfit' with bold weight
- H1: 48px / 700 weight
- H2: 32px / 600 weight
- H3: 24px / 600 weight
- Body: 16px / 400 weight
- Small: 14px / 400 weight

**Spacing System:**

- Base unit: 8px
- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px
- 2xl: 48px
- 3xl: 64px

**Visual Effects:**

- Card shadows: `0 8px 32px rgba(0, 212, 170, 0.1)`
- Hover glow: `0 0 40px rgba(0, 212, 170, 0.3)`
- Glass morphism on cards: `backdrop-filter: blur(10px)`
- Border gradients on active states
- Smooth transitions: 0.3s cubic-bezier(0.4, 0, 0.2, 1)

### Components

**1. QR Type Selector Cards:**

- 5 cards in a row (responsive)
- Each card has: Icon, Title, Description
- States: Default (subtle border), Hover (glow + scale 1.02), Active (gradient border + glow)
- Types: URL, Location, Product, vCard, Text

**2. Input Forms:**

- Floating label inputs
- Dark background with subtle border
- Focus state: Accent border with glow
- Validation states with colored borders
- Icons for each input type

**3. QR Preview Panel:**

- Large QR code display area (300x300px)
- Gradient border frame
- Download buttons: PNG, SVG, PDF
- Size selector dropdown
- Color picker for QR code (optional advanced)

**4. Action Buttons:**

- Primary: Gradient background, white text
- Secondary: Transparent with gradient border
- Hover: Glow effect + slight scale
- Active: Pressed state (scale 0.98)

---

## 3. Functionality Specification

### Core Features

**QR Types Supported:**

1. **URL/Website:**
   - Input: Website URL (with validation)
   - Optional: Custom label/filename

2. **Location (GPS):**
   - Input: Latitude and Longitude
   - Or address input with geocoding option
   - Format: Geo URI

3. **Product (EAN/UPC):**
   - Input: Product code (supports EAN-13, EAN-8, UPC-A, UPC-E)
   - Auto-detection of format

4. **vCard (Contact):**
   - Fields: Name, Phone, Email, Organization, Address, Website
   - Generates standard vCard format

5. **Plain Text:**
   - Input: Any text content
   - Character limit indicator

**User Interactions:**

1. Select QR type → Form updates dynamically with slide animation
2. Enter data → Real-time validation
3. Click Generate → QR code appears with animation
4. Adjust settings → QR updates in real-time
5. Download → File downloads in selected format

**Backend API Endpoints:**

- `POST /api/generate` - Generate QR code
  - Request: `{ type, data, options }`
  - Response: `{ success, qr_image (base64), metadata }`

**Data Handling:**

- All processing done server-side
- QR codes generated using Python qrcode library
- PIL for image manipulation
- Return base64 encoded images for display

### Edge Cases

- Invalid URL format → Show error message
- Invalid GPS coordinates → Validate range (-90 to 90 lat, -180 to 180 lon)
- Invalid product code → Show format hints
- Empty required fields → Disable generate button
- Very long text → Show warning about scan reliability

---

## 4. Acceptance Criteria

### Visual Checkpoints

- [ ] Dark theme with teal/purple accents is visible
- [ ] All 5 QR type cards are displayed
- [ ] Cards have hover and active states with glow effects
- [ ] Form inputs have floating labels and focus states
- [ ] QR preview area shows gradient border
- [ ] Download buttons are styled and functional
- [ ] Responsive design works on mobile/tablet/desktop

### Functional Checkpoints

- [ ] Can generate URL QR code
- [ ] Can generate Location QR code
- [ ] Can generate Product QR code
- [ ] Can generate vCard QR code
- [ ] Can generate Text QR code
- [ ] QR codes are downloadable in multiple formats
- [ ] Form validation works for each type
- [ ] Real-time preview updates

---

## 5. Technical Stack

**Frontend:**

- HTML5
- CSS3 (Custom properties, Grid, Flexbox, Animations)
- Vanilla JavaScript (ES6+)
- Google Fonts

**Backend:**

- Python Flask
- qrcode library
- Pillow (PIL)
- Flask-CORS for cross-origin support

**File Structure:**

```
qr-generator/
├── app.py              # Flask backend
├── requirements.txt    # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css   # Main stylesheet
│   └── js/
│       └── app.js     # Frontend JavaScript
├── templates/
│   └── index.html     # Main HTML file
└── SPEC.md           # This specification
```
