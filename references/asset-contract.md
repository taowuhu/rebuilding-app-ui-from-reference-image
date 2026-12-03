# Independent art, crop and asset contract

## Three distinct artifacts

1. **Full-page design reference**: for visual comparison; not a runtime page background.
2. **Independent artwork**: original photos, brand marks, product illustrations, character images, scene art, intentional background layers. Use supplied source files whenever available.
3. **Real UI components**: text, inputs, buttons, navigation, cards, status indicators, menus and charts; implement natively, not as baked-in pixels.

A white or black background around an animal/product does **not** establish transparency. A PNG extension does not prove transparent pixels. An image cut out of a flattened reference does not necessarily restore hidden/occluded object pixels or produce a reusable asset.

## Asset manifest fields

`ID | intended role | used by screen IDs | original source | filename | format + dimensions | alpha | crop/position | license/approval | version | implementation path`

- **Confirmed** assets: keep ID, visual identity and path, or make an explicitly traceable replacement with permission.
- **Missing** independent assets: search existing assets, request originals when genuinely blocking or mark exact parity blocked. Do not silently invent brand/artwork details. Can develop component structure with clearly marked placeholders if user accepts/proceeds with a provisional version.
- **Cropping from design reference**: acceptable only as a clearly labeled temporary prototype aid when permitted, never represent it as original isolated artwork. Do not create fake transparent edges or cut away legs/accessories because a person was occluded in the mockup.
- **Image optimization**: preserve an untouched source when possible; generate derivative PNG/WebP/etc. with known crop and size. Test the result in actual runtime at target DPR.
- **Layered assets / animation**: for separately animated parts, request or create genuinely separate complete layers; a simple masking crop is not an editable PSD or complete character rig. Do not claim animation support until implemented and tested.

## Anti-regression checks

- Verify every referenced file resolves in the real project and correct case sensitivity (including on case-sensitive packaging/build systems).
- Verify image color profile/aspect ratio, crop safe zones, retina/DPR readability and alpha blending against intended surfaces.
- After migrations, compare original identity/scale/position and ensure no ghost layer, black background, white halo or duplicated hero layer.
