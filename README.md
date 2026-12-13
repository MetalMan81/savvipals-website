# savvi pals landing page (draft)

Plain static site: index.html + assets/ (site.css, site.js, fonts, img, video). No build step.

Preview locally: `cd website && python3 -m http.server 8000`, then open http://localhost:8000
Host anywhere static (GitHub Pages, Netlify, Cloudflare Pages); point savvipals.com at it and redirect savvipal.com.

Images were made from project photos by ~/site-tools/assets.py (crops/resizes only).
Weather screens are host-rendered firmware from photos/_tools/fw-screens/scenes/.

HD weather screens: the real 320x172 firmware renders were upscaled 16x (two passes of Real-ESRGAN x4plus_anime_6B, via spandrel/torch) with _tools/upscale.py, then resized to 1920 wide for the page. 3840-wide PNG masters: photos/fw-screens-hd/.
