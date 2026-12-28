# Third-party components

Emulator68 is a Windows launcher for the following independent emulation projects.
The binaries in runtime retain their respective licenses. Games and console BIOS are not included.

- RetroArch 1.22.2 — GPL-3.0: `libretro/RetroArch/tree/v1.22.2` (название исходного репозитория, без внешнего перехода)
- Nestopia UE libretro — GPL-2.0: `libretro/nestopia` (название исходного репозитория, без внешнего перехода)
- Genesis Plus GX — custom non-commercial license and included third-party licenses: `ekeeke/Genesis-Plus-GX` (название исходного репозитория, без внешнего перехода) (see LICENSE.txt). Used for Sega Master System.
- PPSSPP libretro and PPSSPP 1.19.3 assets — GPL-2.0-or-later and bundled third-party licenses: `hrydgard/ppsspp/tree/v1.19.3` (название исходного репозитория, без внешнего перехода) and `libretro/ppsspp` (название исходного репозитория, без внешнего перехода)
- Beetle PSX HW (Mednafen) — GPL-2.0-or-later: `libretro/beetle-psx-libretro` (название исходного репозитория, без внешнего перехода)

Official binary source: https://buildbot.libretro.com/
Optional Android setup downloads Google Android SDK command-line tools, Emulator, Platform-Tools, Build-Tools and Google APIs system images from Google's repository. Their licenses are presented by sdkmanager for explicit acceptance. They are not bundled in this distribution. See https://developer.android.com/studio/terms .
The setup also downloads Eclipse Temurin OpenJDK 21 from https://adoptium.net/ (GPL-2.0 with Classpath Exception and included third-party notices). The downloaded JDK retains its legal notices in the `legal` directory. Sources: `adoptium/temurin21-binaries` (название исходного репозитория, без внешнего перехода) .
Core DLLs are fetched from the current Windows x64 nightly channel. The download recipe is tools/prepare_runtime.py.
Before redistributing third-party binaries, include the corresponding source and notices required by their licenses.
