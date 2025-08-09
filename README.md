# 🔗 QR Code Generator

A simple Python app that converts any text into scannable QR codes. Perfect for sharing URLs, WiFi passwords, contact information, and more!

## 🚀 Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the App
```bash
python qr_generator.py
```

### Step 3: Follow the Prompts
The app will ask you for:
1. **Text to convert**: Enter any text, URL, or data you want to encode
2. **Filename**: Enter a name for your QR code image (without .png extension)

The QR code will be saved as a PNG image in the same folder.

## 💡 Usage Examples

### Share a Website
```
Enter text for QR code: https://www.google.com
Enter filename (without .png): google_qr
```
Result: Creates `google_qr.png` that opens Google when scanned

### Share WiFi Access
```
Enter text for QR code: WIFI:T:WPA;S:MyHomeNetwork;P:MyPassword123;;
Enter filename (without .png): wifi_qr
```
Result: Creates `wifi_qr.png` that automatically connects phones to your WiFi

### Share Contact Info
```
Enter text for QR code: John Doe
Phone: 555-1234
Email: john@email.com
Enter filename (without .png): contact_qr
```
Result: Creates `contact_qr.png` with contact details

### Simple Message
```
Enter text for QR code: Hello World!
Enter filename (without .png): message_qr
```
Result: Creates `message_qr.png` with your message

## 📱 How to Scan QR Codes

1. **iPhone**: Open the Camera app and point it at the QR code
2. **Android**: Open the Camera app or use Google Lens
3. **Any Phone**: Download a QR code scanner app from your app store

## 🎯 Perfect For

- Sharing website links quickly
- Giving guests your WiFi password
- Sharing contact information at events
- Creating digital business cards
- Sharing social media profiles
- Creating interactive presentations

## ⚡ Tips

- Keep text short for better scanning
- Test your QR codes before sharing
- Use descriptive filenames to organize your codes
- QR codes work best when printed at least 1 inch (2.5cm) square