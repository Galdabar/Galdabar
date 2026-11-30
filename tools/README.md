Regenerate the images:

    pip install fonttools brotli
    python tools/make_header.py <fonts>          # header-*.svg
    python tools/make_svgs.py <fonts> activity.json   # numbers, stack, activity

`<fonts>` holds Archivo[wdth,wght].ttf, Geist[wght].ttf and GeistMono[wght].ttf from github.com/google/fonts (OFL).

The avatar (assets/avatar.png) is an NB2 render: a homage to Michelangelo's Creation of Adam, a marble hand and a robot hand.
