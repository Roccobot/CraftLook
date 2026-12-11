# Upstream renderers

CraftLook packages the official macOS CLI releases listed below. Upstream ships them as universal ZIPs, except SolidCraft, whose macOS CLI is an arm64-only ZIP; CraftLook keeps only the arm64 slice. Each renderer's complete upstream documentation and notices ship in `CraftLook.app/Contents/Resources/Notices/<name>/`. This includes font licenses and VectorCraft's nested PDF backend licenses. VectorCraft also renders SVG files. Each renderer is the latest release, pre-releases included.

| Renderer | Upstream release | CLI archive SHA-256 |
| --- | --- | --- |
| FigCraft | [0.20.0](https://github.com/storytold/figcraft/releases/tag/v0.20.0) | `18afa7cce8e246f7c4e243cb190f4238d6cf29cb74e49a9e9dde4afad6e589bd` |
| DesignCraft | [0.22.0](https://github.com/storytold/designcraft/releases/tag/v0.22.0) | `f960151bfabac87b6aa413a7ebe92722127db3c9ce2d02b2b6353627ef0e5680` |
| VectorCraft | [0.25.3](https://github.com/storytold/vectorcraft/releases/tag/v0.25.3) | `b5ade5891b24b27aed8a4f854d8a06fe95c24c2031d334a6e579f82bd0fc3631` |
| TextureCraft | [0.7.3](https://github.com/storytold/texturecraft/releases/tag/v0.7.3) | `cd4c28da16e2b053eba2c0f7366bda4f060d00bf0d6fd7f5ace961f8339b7e42` |
| SolidCraft | [0.61.0](https://github.com/tangency-labs/solidcraft/releases/tag/v0.61.0) | `87d700fcfe114ce76baea54491924a8eacd724251a8ad98221ec5cfe8d3963e8` |
| FilmCraft | [0.21.1](https://github.com/storytold/filmcraft/releases/tag/v0.21.1) | `97580c16a9ec5f45ca2748fd5d59d689317f947a4776b17a7e236401db877b75` |
| MaterialCraft | [0.5.0](https://github.com/storytold/materialcraft/releases/tag/v0.5.0) | `8eb943f46ea2b32de7a54a8579f54fce3b4257cb09fc3c99fb34d786a9b75d0c` |
| EffectCraft | [0.26.0](https://github.com/storytold/effectcraft/releases/tag/v0.26.0) | `07bab56824ada3801cefee396beb901b275196fcbe9da80dc967744dc1703a90` |

SolidCraft comes from Tangency Labs, the other renderers from the ArtCraft team. The upstream notices offer the renderer code under MIT or Apache-2.0 and identify separate terms for third-party components and ArtCraft branding. The macOS build signs local copies of the CLI executables as part of signing the application, with the hardened runtime and the entitlements of their upstream signature: SolidCraft's allow-unsigned-executable-memory, for the WebAssembly code its wasmtime compiles, is the only one.

## Sparkle

CraftLook updates itself with [Sparkle 2.11.0-beta.2](https://github.com/sparkle-project/Sparkle/releases/tag/2.11.0-beta.2) (release archive SHA-256 `e3a3ba5ef2fce05757284b3fe16233e9c55959ea1dd6c3609837545211d8202b`), the `Sparkle.framework` in `CraftLook.app/Contents/Frameworks/` (the official archive is universal; only the arm64 slice is kept), without its XPC services, which only sandboxed apps use. Sparkle is MIT-licensed, with the notices of the components it includes; its license ships in `CraftLook.app/Contents/Resources/Notices/sparkle/LICENSE`. The build signs the framework and its helpers, `Autoupdate` and `Updater.app`, with the hardened runtime.

## Marks in the app window

The GitHub and Telegram icons of the app window (`Resources/github.svg`, `Resources/telegram.svg` and their PDFs, written by `scripts/icons.py`) are the official marks as drawn by [Simple Icons](https://github.com/simple-icons/simple-icons) 16.38.1, released under CC0-1.0. The marks remain trademarks of GitHub and Telegram ([ARTWORK.md](ARTWORK.md)).
