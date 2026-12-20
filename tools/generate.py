"""
Generates the Bedrock pack and Geyser mappings (custom items v2) for Elytra Chestplates. GalaxyModz

  python3 tools/generate.py <resourcepack folder> <vanilla java textures folder> <output folder>

  <resourcepack folder>  the resourcepack/ folder of https://github.com/Sammcb/ElytraChestplatesDatapack
  <vanilla textures>     assets/minecraft/textures of a 26.x client jar (or the InventivetalentDev/minecraft-assets
                         branch); uses item/*_chestplate*, entity/equipment/humanoid/*, trims/ and palettes/
Writes <output>/bedrock (the Bedrock pack) and <output>/elytra_chestplates.json (the Geyser mappings).
Needs Pillow:  pip install pillow
"""
import json, os, sys, shutil, uuid
from PIL import Image

SRC = sys.argv[1] if len(sys.argv) > 1 else 'tools/source/ElytraChestplatesDatapack/resourcepack'
MC = sys.argv[2] if len(sys.argv) > 2 else 'tools/source/minecraft-assets/assets/minecraft/textures'
OUT = sys.argv[3] if len(sys.argv) > 3 else 'tools/out'
RP = OUT + '/bedrock'
NS = 'elytrachestplates'      # Java namespace of the original pack
BNS = 'ecg'                   # Bedrock namespace (short: Bedrock paths must stay under 80 characters)
TAG = 'elytratrim:'           # trim pattern label written by the companion plugin (same as Customizable Elytras)
VERSION = [1, 0, 0]

shutil.rmtree(OUT, ignore_errors=True)
for d in ('attachables/ecg', 'textures/ecg/chest', 'textures/ecg/icons', 'render_controllers', 'texts'):
    os.makedirs(f'{RP}/{d}', exist_ok=True)

def img(p): return Image.open(p).convert('RGBA')

# armor key -> (java item, vanilla texture name, trim material that uses the darker palette)
ARMORS = {
    'leather':   ('leather_chestplate', 'leather', None),
    'chainmail': ('chainmail_chestplate', 'chainmail', None),
    'iron':      ('iron_chestplate', 'iron', 'iron'),
    'golden':    ('golden_chestplate', 'gold', 'gold'),
    'diamond':   ('diamond_chestplate', 'diamond', 'diamond'),
    'netherite': ('netherite_chestplate', 'netherite', 'netherite'),
    'copper':    ('copper_chestplate', 'copper', 'copper'),
}
LEATHER = (0xA0, 0x65, 0x40)  # default leather colour (-6265536); Geyser can't read the real dye colour
MATS = ['quartz', 'iron', 'netherite', 'redstone', 'copper', 'gold', 'emerald', 'diamond', 'lapis', 'amethyst', 'resin']
PATS = sorted(f[:-4] for f in os.listdir(f'{MC}/trims/entity/humanoid') if f.endswith('.png'))

# ---------------- trims (paletted like Java) ----------------
def row(im): return [im.getpixel((x, 0)) for x in range(im.width)]
key = row(Image.open(f'{MC}/palettes/trim_base.png').convert('L'))
def palette(name):
    return [p[:3] for p in row(img(f'{MC}/palettes/trim/{name}.png'))]
def recolor(im, pal):
    lut = dict(zip(key, pal))
    out = Image.new('RGBA', im.size); dst = out.load(); src = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = src[x, y]
            if a == 0: continue
            n = lut.get(r)
            dst[x, y] = (n[0], n[1], n[2], a) if n else (r, g, b, a)
    return out
def pal_for(mat, armor):
    dark = ARMORS[armor][2] == mat and os.path.exists(f'{MC}/palettes/trim/{mat}_darker.png')
    return palette(mat + '_darker' if dark else mat)
def tint(im, rgb):
    out = im.copy(); px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, a = px[x, y]
            if a: px[x, y] = (r * rgb[0] // 255, g * rgb[1] // 255, b * rgb[2] // 255, a)
    return out

pattern_tex = {p: img(f'{MC}/trims/entity/humanoid/{p}.png') for p in PATS}
icon_trim = img(f'{MC}/trims/items/chestplate_trim.png')
wings_icon = img(f'{SRC}/assets/{NS}/textures/item/chestplate_elytra.png')
wings_icon_b = img(f'{SRC}/assets/{NS}/textures/item/chestplate_elytra_broken.png')

def worn_base(armor):
    t = ARMORS[armor][1]
    im = img(f'{MC}/entity/equipment/humanoid/{t}.png')
    if armor == 'leather':
        im = tint(im, LEATHER); im.alpha_composite(img(f'{MC}/entity/equipment/humanoid/leather_overlay.png'))
    return im
def icon_base(armor):
    j = ARMORS[armor][0]
    im = img(f'{MC}/item/{j}.png')
    if armor == 'leather':
        im = tint(im, LEATHER); im.alpha_composite(img(f'{MC}/item/leather_chestplate_overlay.png'))
    return im

# ---------------- writers ----------------
itx, lang = {}, []
mapping = {'format_version': 2, 'items': {}}
counts = {'items': 0, 'textures': 0}

def save(im, rel):
    im.save(f'{RP}/{rel}.png'); counts['textures'] += 1; return rel

def attach(bid, chest_tex):
    d = {'format_version': '1.10.0', 'minecraft:attachable': {'description': {
        'identifier': f'{BNS}:{bid}',
        'materials': {'chest': 'armor', 'chest_glint': 'armor_enchanted', 'wings': 'elytra', 'wings_glint': 'elytra_glint'},
        'textures': {'chest': chest_tex, 'wings': 'textures/models/armor/elytra', 'enchanted': 'textures/misc/enchanted_actor_glint'},
        'geometry': {'chest': 'geometry.player.armor.chestplate', 'wings': 'geometry.elytra'},
        'scripts': {'parent_setup': 'variable.chest_layer_visible = 0.0;', 'animate': ['offset', 'default_controller']},
        'animations': {'offset': 'animation.armor.chestplate.offset',
                       'default_controller': 'controller.animation.elytra.default', 'default': 'animation.elytra.default',
                       'gliding': 'animation.elytra.gliding', 'sneaking': 'animation.elytra.sneaking',
                       'sleeping': 'animation.elytra.sleeping', 'swimming': 'animation.elytra.swimming'},
        'render_controllers': ['controller.render.ecg_chest', 'controller.render.ecg_wings']}}}
    json.dump(d, open(f'{RP}/attachables/ecg/{bid}.json', 'w'), separators=(',', ':'))

def define(java_item, bid, model, name, icon_key, preds, prio):
    e = {'type': 'definition', 'model': model, 'bedrock_identifier': f'{BNS}:{bid}', 'display_name': name,
         'bedrock_options': {'icon': icon_key, 'allow_offhand': False, 'display_handheld': False,
                             'creative_category': 'equipment'},
         'components': {'minecraft:equippable': {'slot': 'chest'}}}
    if preds:
        e['predicate'] = preds if len(preds) > 1 else preds[0]
        if len(preds) > 1: e['predicate_strategy'] = 'and'
    if prio: e['priority'] = prio
    mapping['items'].setdefault(f'minecraft:{java_item}', []).append(e)
    lang.append(f'item.{BNS}:{bid}.name={name}')
    counts['items'] += 1

BROKEN = {'type': 'condition', 'property': 'broken'}
def tm(m): return {'type': 'match', 'property': 'trim_material', 'value': f'minecraft:{m}'}
def tp(p): return {'type': 'match', 'property': 'custom_model_data', 'value': TAG + p, 'index': 0}
def nice(s): return ' '.join(w.capitalize() for w in s.split('_'))

def build(armor, java_item, prefix, name):
    """All Bedrock items for one look (armor) on one Java item."""
    model = f'{NS}:elytra_{armor}_chestplate'
    # icons are shared between Java items with the same look
    def icon(mat, broken):
        k = f'ecg_{armor}' + (f'_{mat}' if mat else '') + ('_b' if broken else '')
        if k not in itx:
            im = (wings_icon_b if broken else wings_icon).copy()
            im.alpha_composite(icon_base(armor))
            if mat: im.alpha_composite(recolor(icon_trim, pal_for(mat, armor)))
            itx[k] = {'textures': save(im, f'textures/ecg/icons/{k[4:]}')}
        return k
    # worn textures are shared too
    def worn(mat, pat):
        rel = f'textures/ecg/chest/{armor}' + (f'_{mat}_{pat}' if mat else '')
        if not os.path.exists(f'{RP}/{rel}.png'):
            im = worn_base(armor)
            if mat: im.alpha_composite(recolor(pattern_tex[pat], pal_for(mat, armor)))
            save(im, rel)
        return rel
    for broken in (False, True):
        sfx = '_b' if broken else ''
        extra = [BROKEN] if broken else []
        bid = f'{prefix}{armor}{sfx}'
        define(java_item, bid, model, name, icon(None, broken), extra, 1 if broken else 0)
        attach(bid, worn(None, None))
        for m in MATS:
            for p in PATS:
                bid = f'{prefix}{armor}_{m}_{p}{sfx}'
                define(java_item, bid, model, name, icon(m, broken), extra + [tm(m), tp(p)], 11 if broken else 10)
                attach(bid, worn(m, p))

for armor, (java_item, _, _) in ARMORS.items():
    build(armor, java_item, '', f'Elytra {nice(java_item)}')
# Known issue of the original: a diamond elytra chestplate upgraded to netherite keeps the diamond look on Java.
# Show it the same on Bedrock instead of as a plain netherite chestplate.
build('diamond', 'netherite_chestplate', 'n_', 'Elytra Netherite Chestplate')

# ---------------- render controllers (chest + wings on one attachable) ----------------
json.dump({'format_version': '1.8.0', 'render_controllers': {
    'controller.render.ecg_chest': {'geometry': 'Geometry.chest',
        'materials': [{'*': 'variable.is_enchanted ? Material.chest_glint : Material.chest'}],
        'textures': ['Texture.chest', 'Texture.enchanted']},
    'controller.render.ecg_wings': {'geometry': 'Geometry.wings',
        'materials': [{'*': 'variable.is_enchanted ? Material.wings_glint : Material.wings'}],
        'textures': ['Texture.wings', 'Texture.enchanted']}}},
    open(f'{RP}/render_controllers/ecg.render_controllers.json', 'w'), indent=1)

json.dump({'resource_pack_name': 'elytra_chestplates', 'texture_name': 'atlas.items', 'texture_data': itx},
          open(f'{RP}/textures/item_texture.json', 'w'), separators=(',', ':'))
open(f'{RP}/texts/en_US.lang', 'w').write('\n'.join(lang) + '\n')
json.dump(['en_US'], open(f'{RP}/texts/languages.json', 'w'))
json.dump({'format_version': 2, 'header': {
    'name': 'Elytra Chestplates (Geyser)',
    'description': 'Bedrock port of Elytra Chestplates by Sammcb - port by GalaxyModz',
    'uuid': str(uuid.uuid5(uuid.NAMESPACE_DNS, 'galaxymodz.elytra-chestplates.header')),
    'version': VERSION, 'min_engine_version': [1, 21, 0]},
    'modules': [{'type': 'resources', 'uuid': str(uuid.uuid5(uuid.NAMESPACE_DNS, 'galaxymodz.elytra-chestplates.res')), 'version': VERSION}]},
    open(f'{RP}/manifest.json', 'w'), indent=1)
if os.path.exists(f'{SRC}/pack.png'):
    Image.open(f'{SRC}/pack.png').convert('RGBA').resize((256, 256), Image.NEAREST).save(f'{RP}/pack_icon.png')
json.dump(mapping, open(f'{OUT}/elytra_chestplates.json', 'w'), separators=(',', ':'))
print('armors', len(ARMORS), 'patterns', len(PATS), 'materials', len(MATS),
      'bedrock items', counts['items'], 'textures', counts['textures'])
