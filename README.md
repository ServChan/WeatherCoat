<img src="src/client/resources/assets/weathercoat/icon.png" alt="" width="72" align="right">

# Weather Coat

Rain darkens a mob’s coat. Snow collects on the surfaces facing the sky. When the weather clears, they dry or thaw a stage at a time.

**Minecraft 26.3 · Fabric · Java 25 · Client only**

[Руководство на русском](docs/USER_GUIDE_RU.md) · [English guide](docs/USER_GUIDE_EN.md) · [Changelog](CHANGELOG.md)

![Field illustration of wetting and drying across three stages](docs/media/01-wetting.png)

## Как увидеть эффект

1. Найди моба под открытым небом во время дождя. Шерсть или кожа меняется постепенно, появляются капли. Под крышей моб не должен намокать от дождя.
2. В снежном биоме посмотри на спину и голову: снег в первую очередь оседает сверху. После осадков покров постепенно уходит.
3. В **Mod Menu → Weather Coat** можно менять время стадий, включать лужи и снег на земле, ограничивать дальность или исключать конкретных мобов. Горячих клавиш нет. Серверу и другим игрокам мод не нужен.

![Field illustration of exposed and sheltered surfaces collecting snow at different rates](docs/media/02-snowline.png)

*Схемы принципа работы, не скриншоты. [Редактируемые оригиналы PhotoCraft](docs/media/source/).*

## Settings in game

![Actual Minecraft 26.3 settings screen at GUI scale 3](docs/media/settings-normal.png)

[Failed save in Minecraft](docs/media/settings-save-failed.png): the window stays open and keeps the edited toggle. [How the packaged JAR was checked](qa/README.md#recorded-run).

## Install and build

- Minecraft **26.3**, Fabric Loader **0.19.3+**, Fabric API **0.161.0+26.3**, Java **25**. Mod Menu is optional for settings.
- This branch builds the candidate `weather-coat-1.1.1-rc.1-mc26.3-fabric.jar`. Build with `.\gradlew.bat build` (Windows) or `./gradlew build` (Linux/macOS), then copy the player JAR from `build/libs/` to `mods/`. The sources archive is not the mod.
- The mod changes rendering, not gameplay. Save settings explicitly; the file is `config/weathercoat.json`. If saving fails, the settings screen remains open so you can retry.

**Support:** [Issues](https://github.com/ServChan/WeatherCoat/issues). Include the Minecraft, Fabric and mod versions and whether the test was during rain, snow or drying. [MIT license](LICENSE).
