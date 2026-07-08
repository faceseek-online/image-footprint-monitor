# Image Footprint Monitor

See where your face appears online — built on the [FaceSeek Face Search API](https://www.faceseek.online/api-docs).

> Point it at your own photo to discover which sites and profiles use your picture — the first step to reclaiming your privacy.

## How it works

This example sends a photo to the FaceSeek reverse face search API, which looks
for the **same face** across the public web (not just an identical image file)
and returns the matching source URLs with a similarity score.

## Quick start

```bash
git clone https://github.com/faceseek-online/image-footprint-monitor.git
cd image-footprint-monitor
pip install -r requirements.txt
export FACESEEK_API_KEY="fsk_your_key"
python main.py path/to/photo.jpg
```

Get a **free API key** at [www.faceseek.online](https://www.faceseek.online) — free daily searches are included.

## Learn more

- 📖 Guide: [Remove Your Photos From Face Search Engines](https://www.faceseek.online/blog/remove-your-photos-from-face-search-engines)
- 🔎 Try it live: [Image Footprint Monitor](https://www.faceseek.online/find-my-photos)
- 📚 API docs: https://www.faceseek.online/api-docs
- 🌐 FaceSeek: https://www.faceseek.online

## License

MIT
