# MuxJK

A programming font with Japanese and Korean support, built by merging:

- **[Explex](https://github.com/yuru7/Explex)** (0xProto + IBM Plex Sans JP) - English + Japanese
- **[IBM Plex Sans KR](https://github.com/IBM/plex)** - Korean (Hangul)
- **[Nerd Fonts](https://github.com/ryanoasis/nerd-fonts)** - Developer icons

Based on the Explex35 Console Nerd Font variant (half-width:full-width = 3:5 ratio).

## Features

- High-legibility programming font ([0xProto](https://github.com/0xType/0xProto))
- Full Japanese support (IBM Plex Sans JP)
- Full Korean/Hangul support (IBM Plex Sans KR)
- 3,600+ Nerd Font icons
- 4 weights: Regular, Bold, Italic, BoldItalic

## Installation

### Manual

Download the `.ttf` files from the `fonts/` directory and install them on your system.

### macOS

```bash
cp fonts/MuxJK-*.ttf ~/Library/Fonts/
```

## Usage

### Ghostty

```
font-family = MuxJK
```

### Terminal / Editor

Set `MuxJK` as your font family.

## Building from source

Requires [FontForge](https://fontforge.org/):

```bash
brew install fontforge

# Download source fonts:
# 1. Explex NF from https://github.com/yuru7/Explex/releases
# 2. Install IBM Plex Sans KR: brew install --cask font-ibm-plex-sans-kr

# Run the merge script (adjust paths in merge.py as needed)
fontforge -script merge.py
```

## License

[SIL Open Font License 1.1](LICENSE)

## Credits

- [0xProto](https://github.com/0xType/0xProto) by 0xType Project Authors
- [Explex](https://github.com/yuru7/Explex) by Yuko Otawara
- [IBM Plex](https://github.com/IBM/plex) by IBM Corp.
- [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) by Ryan L McIntyre
