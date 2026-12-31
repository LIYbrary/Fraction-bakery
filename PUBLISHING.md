# Publishing Fraction Bakery to Google Play and the Microsoft Store

The app is a PWA at https://liybrary.github.io/Fraction-bakery/. Both store packages are made with PWABuilder from that URL, the same way as Sound Garden, Geography Bee and Codebusters.

## Already done in this repo
- `manifest.webmanifest`: name, short name, colours, 192 and 512 icons, maskable icon, `education` and `kids` categories.
- `sw.js`: works offline (app files network-first, Google Fonts saved after first load).
- `privacy.html`: no data collected, no ads, no analytics, no accounts.
- `icons/`: `icon-192.png`, `icon-512.png` (store icon), `maskable-512.png` (Android adaptive icon), `feature-graphic-1024x500.png` (Play feature graphic).
- Page description, social-preview tags and LearningResource structured data for Google Search.
- The launch page and sitemap at LIYbrary.github.io list the app.

## Google Play
1. Go to https://www.pwabuilder.com, enter the URL above and choose **Package for stores → Android**.
2. Package id: `io.github.liybrary.fractionbakery`. App name: `Fraction Bakery`. Download the zip, and keep the signing key and its passwords safe.
3. Add the zip's `assetlinks.json` entry to `LIYbrary/LIYbrary.github.io` at `.well-known/assetlinks.json` (add it to the existing array, which already holds the other three apps). Once Play App Signing is on, also add the SHA-256 fingerprint from Play Console → App integrity. Without this, the app shows a browser address bar.
4. In Play Console, create the app (free) and upload the `.aab`. Then fill in:
   - Privacy policy: https://liybrary.github.io/Fraction-bakery/privacy.html
   - Data safety: no data collected or shared.
   - Ads: no ads.
   - Target audience: ages 6–8 and 9–12 (grades 3–6 are roughly ages 8–12; do not tick 5 and under). This puts the app under the Families policy: no ads, no analytics, nothing collected (already true). Google Fonts is the only outside request; it sends no personal data.
   - Content rating questionnaire: Education category, no violence, no user interaction, no purchases. Expect "Everyone" / PEGI 3.
   - Store listing: paste from `STORE_LISTING.md`. Icon: `icons/icon-512.png`.
   - Feature graphic: `icons/feature-graphic-1024x500.png`. At least 2 phone screenshots: still to make (see "Still needed").

## Microsoft Store
1. In Partner Center (same account as the other apps), **reserve the name** `Fraction Bakery`. Open the app's **Product identity** page and note the Package ID, Publisher ID and Publisher display name.
2. In PWABuilder choose **Package for stores → Windows**, and enter those three values. Download the zip (it has `.msixbundle` and `.classic.appxbundle` files).
3. In Partner Center, create a submission:
   - Packages: upload both bundles.
   - Pricing: free. Markets: all.
   - Properties: category Education → Kids and family; privacy policy URL as above; no data collected.
   - Age ratings: complete the IARC questionnaire (same answers as Play).
   - Store listing: paste from `STORE_LISTING.md`. Add at least 1 desktop screenshot (1366×768 or larger) and the 512 icon.
4. After it's live, add its store badge to the "Install on Windows" list on the launch page, using a link of the form `https://apps.microsoft.com/detail/<STORE-ID>?cid=liybrary-hub&mode=direct`, like the others.

## Still needed (needs you or a real device)
- **Screenshots**: open the app full screen and capture the bakery front page, a station menu, a fraction problem (e.g. "Shade it") and a decimal problem (e.g. "Number line"). Play: phone portrait, at least 1080 px on the short side. Microsoft: 1366×768 or larger.
- **Developer accounts**: Google Play Console and Microsoft Partner Center (both already used for the other apps).
- **Signing key** from PWABuilder: back it up. Losing it means you can't update the Play app.

## When updating the app later
Bump `CACHE` in `sw.js` (e.g. `fraction-bakery-v2`) so installed copies pick up the change.
