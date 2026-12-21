<p align="center">
  <img src="images/icon.png" alt="Elytra Chestplates" width="160">
</p>

<h1 align="center">Elytra Chestplates for Geyser</h1>

<p align="center">
  Bedrock support for Sammcb's Elytra Chestplates. Paper 1.21.4 to 26.4.
</p>

<p align="center">
  <a href="../../releases/latest"><img src="https://img.shields.io/badge/Download-Latest%20release-2ea44f?style=for-the-badge&logo=github" alt="Download"></a>
  <a href="https://modrinth.com/datapack/elytra-chestplates"><img src="https://img.shields.io/badge/Original%20datapack-Modrinth-1bd96a?style=for-the-badge&logo=modrinth&logoColor=white" alt="Original datapack on Modrinth"></a>
  <a href="https://github.com/Sammcb/ElytraChestplatesDatapack"><img src="https://img.shields.io/badge/Original%20source-GitHub-181717?style=for-the-badge&logo=github" alt="Original on GitHub"></a>
</p>

---

## About

[Elytra Chestplates](https://modrinth.com/datapack/elytra-chestplates) is a datapack and resource pack made by [Sammcb](https://github.com/Sammcb). In a smithing table you combine a chestplate, an elytra and a phantom membrane into one item: a chestplate with an elytra on its back. You keep your armor and can still fly.

It only works on Java though, so I made this port to get it working for Bedrock players on Geyser servers too. It has:

- A Bedrock pack + Geyser mappings, so elytra chestplates show up on Bedrock as a chestplate with wings, in the inventory and on the player
- Trims on the chestplate part, broken icons, and all 7 chestplates (leather, chainmail, iron, gold, diamond, netherite, copper)
- Support in the [Customizable Elytras for Geyser](https://github.com/BetaDevlopment/CustomizableElytras-Geyser) plugin: a working smithing table for Bedrock players, and a fix so they can fly with an elytra chestplate (needs packetevents)

This is not an official release from Sammcb, all credit for the original goes to them.

## How to make one

In a smithing table, on Java and on Bedrock:

| Slot | Item |
|---|---|
| Template (left) | Phantom membrane |
| Base (middle) | A chestplate: leather, chainmail, iron, gold, diamond or netherite (copper from 1.21.9) |
| Addition (right) | Elytra |

<p align="center"><img src="images/showcase/recipes.png" alt="All smithing table recipes" width="700"></p>

The result is the same chestplate with an elytra on its back. It says **Elytra: Equipped** in its lore.

- **What it keeps:** everything from the chestplate: its enchantments, armor trim, name and durability. It protects like the chestplate and you can fly with it.
- **What it loses:** the elytra itself is used up. Its enchantments and durability are not kept.
- **Durability:** it uses the chestplate's durability. Gliding stops when it's about to break, like a normal elytra. Repair it like the chestplate.
- **Taking it apart:** there's no recipe to get the elytra back, so pick the chestplate you want to keep first.
- **Trims:** put a trim on it in the smithing table like on any chestplate. The trim shows on the chestplate part, not on the wings.
- **On Bedrock:** right-click a smithing table (or type `/elytra`) and the plugin opens its own smithing table with the same three slots. The real Bedrock smithing table refuses this recipe.

The slot order is the same in every version of the datapack, from 1.21.4 to 26.4.

## Everything you can make

### The 7 elytra chestplates

| Elytra Leather Chestplate | Elytra Chainmail Chestplate | Elytra Iron Chestplate | Elytra Golden Chestplate | Elytra Diamond Chestplate | Elytra Netherite Chestplate | Elytra Copper Chestplate |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| <img src="images/items/elytra_leather_chestplate.png" width="64" alt="Elytra Leather Chestplate"> | <img src="images/items/elytra_chainmail_chestplate.png" width="64" alt="Elytra Chainmail Chestplate"> | <img src="images/items/elytra_iron_chestplate.png" width="64" alt="Elytra Iron Chestplate"> | <img src="images/items/elytra_golden_chestplate.png" width="64" alt="Elytra Golden Chestplate"> | <img src="images/items/elytra_diamond_chestplate.png" width="64" alt="Elytra Diamond Chestplate"> | <img src="images/items/elytra_netherite_chestplate.png" width="64" alt="Elytra Netherite Chestplate"> | <img src="images/items/elytra_copper_chestplate.png" width="64" alt="Elytra Copper Chestplate"> |
| <img src="images/items/elytra_leather_chestplate_broken.png" width="48" alt="Broken Elytra Leather Chestplate"> | <img src="images/items/elytra_chainmail_chestplate_broken.png" width="48" alt="Broken Elytra Chainmail Chestplate"> | <img src="images/items/elytra_iron_chestplate_broken.png" width="48" alt="Broken Elytra Iron Chestplate"> | <img src="images/items/elytra_golden_chestplate_broken.png" width="48" alt="Broken Elytra Golden Chestplate"> | <img src="images/items/elytra_diamond_chestplate_broken.png" width="48" alt="Broken Elytra Diamond Chestplate"> | <img src="images/items/elytra_netherite_chestplate_broken.png" width="48" alt="Broken Elytra Netherite Chestplate"> | <img src="images/items/elytra_copper_chestplate_broken.png" width="48" alt="Broken Elytra Copper Chestplate"> |

The bottom row is how each one looks when it's about to break (1 durability left).

### With trims

Every chestplate can get every trim material. The icon shows the trim colour:

<p align="center"><img src="images/showcase/all_items.png" alt="All elytra chestplates with every trim material" width="900"></p>

All 18 trim patterns work too. They show on the chestplate part when you wear it:

<p align="center"><img src="images/showcase/patterns_iron_gold.png" alt="Trim patterns on an Elytra Iron Chestplate with a gold trim" width="700"></p>
<p align="center"><img src="images/showcase/patterns_netherite_amethyst.png" alt="Trim patterns on an Elytra Netherite Chestplate with an amethyst trim" width="700"></p>

That's 7 chestplates × 11 trim materials × 18 patterns, plus the 7 without a trim: **1393 looks**, all of them in the Bedrock pack.

## Bedrock look

<p align="center"><img src="images/icons.png" alt="Inventory icons" width="700"></p>
<p align="center"><sub>Inventory icons on Bedrock: plain, with a gold trim, and broken</sub></p>

<p align="center"><img src="images/worn.png" alt="Worn chestplates" width="600"></p>
<p align="center"><sub>The chestplate part when worn, plain and with a bolt trim. The wings are the normal elytra wings.</sub></p>

## Downloads

Everything for Bedrock is on the [latest release](../../releases/latest). One set of files works for every Minecraft version.

| File | What it is | Where it goes |
|---|---|---|
| `ElytraChestplates_Geyser.mcpack` | Bedrock resource pack | `plugins/Geyser-Spigot/packs/` |
| `elytra_chestplates.json` | Geyser item mappings | `plugins/Geyser-Spigot/custom_mappings/` |
| `ElytraChestplates-ItemsAdder-1.21.4.zip` | Sammcb's Java resource pack (v1.1.0, 1.21.4) as an ItemsAdder content folder, for servers that send their resource pack with ItemsAdder | `plugins/ItemsAdder/contents/` (optional) |
| `CustomizableElytrasGeyser-1.3.0.jar` (or newer) | Companion plugin, from [Customizable Elytras for Geyser](https://github.com/BetaDevlopment/CustomizableElytras-Geyser/releases/latest) | `plugins/` |

The plugin is shared with Customizable Elytras: one jar does both. If you run both datapacks, install it once.

### The datapack for your version

You also need the original datapack (`elytra-chestplates.zip`) and Java resource pack (`ElytraChestplates.zip`) from Sammcb. Every release of it is made for one Minecraft version, so pick the right one:

| Your server | Elytra Chestplates release |
|---|---|
| Paper 1.21.4 | [v1.1.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.1.0) |
| Paper 1.21.5 | [v1.2.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.2.0) |
| Paper 1.21.6 | none, there's no release for 1.21.6 |
| Paper 1.21.7 – 1.21.8 | [v1.3.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.3.0) |
| Paper 1.21.9 – 1.21.10 | [v1.4.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.4.0) |
| Paper 1.21.11 | [v1.5.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.5.0) |
| Paper 26.1.x | [v1.6.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.6.0) |
| Paper 26.2 | [v1.7.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.7.0) |
| Paper 26.3 | [v1.8.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.8.0) |
| Paper 26.4 | [v1.9.0](https://github.com/Sammcb/ElytraChestplatesDatapack/releases/tag/v1.9.0) |

Good to know:
- The copper elytra chestplate only exists from 1.21.9, because copper armor was added then.
- The Bedrock smithing table from the plugin reads the recipes from your server, so it always matches the datapack version you run.

## Requirements

- Paper 1.21.4 to 26.4 (or a fork of Paper)
- The Elytra Chestplates datapack and Java resource pack for your version (see above)
- Geyser with `enable-custom-content: true`
- Floodgate, for the Bedrock smithing table and the glide fix
- packetevents, for the glide fix. Optional, but without it Bedrock players can't fly with an elytra chestplate on most Geyser builds (see below)
- Java 21 or newer

## Setup

1. Put the datapack in your world's `datapacks` folder and set the Java resource pack as your server resource pack. **Using ItemsAdder?** Then ItemsAdder sends the server resource pack, so unzip `ElytraChestplates-ItemsAdder-1.21.4.zip` in `plugins/ItemsAdder/contents/` and run `/iazip` instead (Paper 1.21.4 only; for other versions add Sammcb's resource pack for your version to your ItemsAdder pack yourself). Its `armor_trims.json` and wing trim textures are the same files as in the Customizable Elytras ItemsAdder pack, so the two can be installed together.
2. Put `CustomizableElytrasGeyser-1.3.0.jar` (or newer) and [packetevents](https://modrinth.com/plugin/packetevents) in `plugins/`.
3. Put `ElytraChestplates_Geyser.mcpack` in `plugins/Geyser-Spigot/packs/`.
4. Put `elytra_chestplates.json` in `plugins/Geyser-Spigot/custom_mappings/`.
5. In Geyser's `config.yml`, make sure this is on (on newer Geyser versions it's under `gameplay:`):
   ```yaml
   enable-custom-content: true
   ```
6. Fully restart the server. Geyser only reads mappings at start-up.

When the server starts, the plugin logs which datapacks it found, for example `Datapacks: Customizable Elytras not found, Elytra Chestplates found.`

## How it works

On Java nothing changes. You use the datapack and the smithing table like normal.

For Bedrock:

- **The item.** An elytra chestplate is still a normal chestplate (an `iron_chestplate` with the `glider` component and its own `item_model`). The mapping turns it into a Bedrock item with the same icon as Java, and when worn it draws the chestplate and the elytra wings together.
- **Trims.** Like on Java, trims go on the chestplate part, not on the wings. Geyser can read the trim material but not the pattern, so the plugin writes the pattern on the item as a custom model data string (`elytratrim:<pattern>`). Java doesn't use it.
- **Leather.** Geyser can't see the dye colour, so a leather elytra chestplate shows in the default leather colour on Bedrock.
- **Netherite upgrade.** On Java a diamond elytra chestplate keeps the diamond look after a netherite upgrade (a known issue of the original). Bedrock shows it the same way, so both look alike.
- **Smithing table.** The Bedrock client refuses smithing recipes it doesn't know ([GeyserMC/Geyser#4706](https://github.com/GeyserMC/Geyser/issues/4706)). The plugin gives Bedrock players its own smithing table that uses every smithing recipe on the server, so they can make elytra chestplates too.
- **Flying.** Bedrock only lets you glide with a plain vanilla elytra in your own chest slot.
  - Newer Geyser builds (since November 2026) turn everything with the `glider` component into a plain elytra on Bedrock. You can fly, but everyone sees a plain elytra instead of your chestplate. With packetevents, the plugin fixes that: other players see the chestplate with wings, and you only get a plain elytra yourself while you're in the air.
  - Older Geyser builds show the chestplate, but you can't fly with it. With packetevents the plugin sends you a plain elytra while you're in the air, so you can.
  - Your real item on the server never changes. Protection still comes from the chestplate.

## Java vs Bedrock

| | Java | Bedrock |
|---|---|---|
| Chestplate + wings when worn | Yes | Yes |
| Icon in the inventory | Yes | Yes |
| Broken look | Yes | Yes |
| Trims on the chestplate | Yes | Yes, with the plugin |
| Leather colour | Any colour | Default colour only |
| Making one | Smithing table | Smithing table (plugin version) |
| Flying | Yes | Yes, with packetevents (your own looks like a plain elytra while flying) |
| Capes on the wings | Yes | No, normal elytra wings |

## Together with Customizable Elytras

You can run both datapacks on one server with the same plugin. On Java, both resource packs have files at `minecraft/textures/trims/entity/wings/`, so put the **Customizable Elytras pack above Elytra Chestplates**, otherwise trims on elytras stop showing. A trimmed elytra chestplate then also shows the trim on its wings on Java. On Bedrock the two packs don't touch each other.

## Troubleshooting

**The item is purple and black on Java, and the "Safe Flight" advancement shows `advancements.end.elytra_chestplate.title`.** The Java resource pack isn't loaded: the datapack is, but the models and the advancement text are in Sammcb's resource pack. Add it to your server resource pack, or with ItemsAdder use `ElytraChestplates-ItemsAdder-1.21.4.zip`.

**Trimmed elytra chestplates have purple and black wings on Java.** No pack on the server adds the wing trims to the trim atlas. Use the newest ItemsAdder zip from the release (it has them), or add Sammcb's `assets/minecraft/atlases/armor_trims.json` and `textures/trims/entity/wings/` to your resource pack.

**On Bedrock the armor bar doesn't go up when you wear one.** Bedrock can only glide with a real elytra in the chest slot, so the wearer's own client sees an elytra there and counts 0 armor for it. You're still protected, the server uses the real chestplate. Only the armor bar on your own screen is off.

**Bedrock players see a normal chestplate.** Check that `enable-custom-content` is on, the json is in `custom_mappings`, and that you did a full restart.

**Bedrock players see a plain elytra instead of the chestplate.** You're on a newer Geyser build. Install packetevents and the plugin.

**Bedrock players can't fly with it.** Install packetevents and Floodgate and don't set `glide-fix` to `off` in the plugin's config. If gliding sometimes doesn't start, try `glide-fix: always`.

**Trims show on the icon but not when worn.** The plugin isn't installed, or `trim-labels` is turned off in its config.

**Purple and black textures on Bedrock.** The `.mcpack` isn't in the `packs` folder, or the player declined the resource pack.

**The datapack doesn't load.** You probably have the wrong release for your version, check the table above and `/datapack list`.

## Building

The Bedrock pack and mappings are made with `tools/generate.py`:

```bash
pip install pillow
python3 tools/generate.py <ElytraChestplatesDatapack/resourcepack> <vanilla assets/minecraft/textures> <output folder>
```

The vanilla textures have to be from 26.x (the trim palettes moved to `textures/palettes/` there). Run it again if Sammcb changes the textures.

## Repo layout

| Path | What it is |
|---|---|
| `geyser/ElytraChestplates_Geyser.mcpack` | The Bedrock pack |
| `geyser/elytra_chestplates.json` | The Geyser mappings |
| `itemsadder/elytra_chestplates/` | Sammcb's Java resource pack (v1.1.0, 1.21.4) as ItemsAdder content, with the shared wing trim atlas; zipped for each release |
| `tools/generate.py` | Makes the pack and mappings |
| `images/` | Images for this page |

The plugin lives in [Customizable Elytras for Geyser](https://github.com/BetaDevlopment/CustomizableElytras-Geyser).

## Credits

- **Elytra Chestplates** (datapack, resource pack, textures and idea): [Sammcb](https://github.com/Sammcb), [Modrinth](https://modrinth.com/datapack/elytra-chestplates), [GitHub](https://github.com/Sammcb/ElytraChestplatesDatapack)
- **Bedrock / Geyser port:** GalaxyModz
  - support@galaxymodz.com
  - Discord: GalaxyModz
  - GitHub: [BetaDevlopment](https://github.com/BetaDevlopment)

Please support the original creator on [Modrinth](https://modrinth.com/datapack/elytra-chestplates)!

## License

The original Elytra Chestplates is MIT, this port is MIT too. See [LICENSE](LICENSE).

*Not affiliated with Mojang, Microsoft, GeyserMC or the original creator.*
