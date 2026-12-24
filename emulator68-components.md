# Third-party components

Emulator68 is a Windows launcher for the following independent emulation projects.
The binaries in runtime retain their respective licenses. Games and console BIOS are not included.

- RetroArch 1.22.2 — GPL-3.0: https://github.com/libretro/RetroArch/tree/v1.22.2
- Nestopia UE libretro — GPL-2.0: https://github.com/libretro/nestopia
- Genesis Plus GX — custom non-commercial license and included third-party licenses: https://github.com/ekeeke/Genesis-Plus-GX (see LICENSE.txt). Used for Sega Master System.
- PPSSPP libretro and PPSSPP 1.19.3 assets — GPL-2.0-or-later and bundled third-party licenses: https://github.com/hrydgard/ppsspp/tree/v1.19.3 and https://github.com/libretro/ppsspp
- Beetle PSX HW (Mednafen) — GPL-2.0-or-later: https://github.com/libretro/beetle-psx-libretro

Official binary source: https://buildbot.libretro.com/
Optional Android setup downloads Google Android SDK command-line tools, Emulator, Platform-Tools, Build-Tools and Google APIs system images from Google's repository. Their licenses are presented by sdkmanager for explicit acceptance. They are not bundled in this distribution. See https://developer.android.com/studio/terms .
The setup also downloads Eclipse Temurin OpenJDK 21 from https://adoptium.net/ (GPL-2.0 with Classpath Exception and included third-party notices). The downloaded JDK retains its legal notices in the `legal` directory. Sources: https://github.com/adoptium/temurin21-binaries .
Core DLLs are fetched from the current Windows x64 nightly channel. The download recipe is tools/prepare_runtime.py.
Before redistributing third-party binaries, include the corresponding source and notices required by their licenses.
