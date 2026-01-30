# 🤖 Google Play Store Submission Guide (2026 Edition)

This guide provides the exact technical steps to convert **Chromawave Rush 6.0** into a high-performance Android App for the Google Play Store.

## 1. The 2026 Standards Check

Before starting, ensure you meet these mandatory Google requirements:

- **Format**: **Android App Bundle (.aab)** is mandatory for all new apps.
- **Target API**: Must target **Android 15 (API Level 35)** or higher.
- **Testing**: New personal accounts must complete a **14-day closed test** with at least **20 testers**.
- **Signing**: Enroll in **Play App Signing** (Google-managed keys).

---

## 2. PWA to App Conversion (.aab)

### Option A: Using Bubblewrap (Recommended for PWAs)

Bubblewrap is the official CLI tool to generate a Google Play-ready Android project from a PWA.

1. **Install**: `npm i -g @bubblewrap/cli`
2. **Initialize**: `bubblewrap init --manifest=https://your-domain.com/manifest.webmanifest`
3. **Build**: `bubblewrap build`
   - This will generate a signed `.aab` file automatically.

### Option B: Android Studio (Manual Wrapper)

If you prefer a custom WebView wrapper:

1. Open your project in Android Studio.
2. Go to **Build > Generate Signed Bundle / APK...**
3. Select **Android App Bundle** and click Next.
4. Follow the prompts to create/use a KeyStore.

### Option C: Cordova / Capacitor

Run the following to output a bundle instead of an APK:

```bash
cordova build android --release -- --packageType=bundle
```

---

## 3. Metadata & Assets

Prepare these items for the Play Console:

| Asset                 | Requirement               | File to Use                                            |
| :-------------------- | :------------------------ | :----------------------------------------------------- |
| **App Icon**          | 512x512 PNG               | `icon_512.png`                                         |
| **Feature Graphic**   | 1024x500 PNG              | Create from `cover_landscape.png`                      |
| **Screenshots**       | At least 2 (Phone/Tablet) | Capture during gameplay                                |
| **Short Description** | Max 80 characters         | "AI-driven synthwave runner. Can you beat the Cortex?" |

---

## 4. Digital Asset Links (The "No Address Bar" Fix)

To make your app look like a native app (removing the browser URL bar), you must verify ownership:

1. Generate an `assetlinks.json` file.
2. Place it in: `https://your-domain.com/.well-known/assetlinks.json`
3. Bubblewrap usually generates this file for you in the output folder.

---

## 5. Submission Checklist

1. [ ] Pay the **$25 One-time Developer Fee**.
2. [ ] Upload the `.aab` file to **Internal Testing** first.
3. [ ] Start the **Closed Testing** period (20 testers for 14 days).
4. [ ] Fill out the **App Content** forms (Data Safety, Age Rating).
5. [ ] Apply for **Production** access.

**Good luck! Your AI-driven masterpiece is ready for the world.**
