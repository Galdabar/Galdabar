Regenerate the images:

    pip install fonttools brotli
    python tools/make_header.py <fonts>          # header-*.svg
    python tools/make_svgs.py <fonts> activity.json   # numbers, stack, activity, avatar

`<fonts>` holds Archivo[wdth,wght].ttf, Geist[wght].ttf and GeistMono[wght].ttf from github.com/google/fonts (OFL).
