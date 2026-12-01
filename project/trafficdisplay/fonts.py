import lvgl as lv


class Fonts:
    """
    Fonts is a static class which holds responsibility for all the extra fonts
    (lv.font_t as attributes) that are available within Traffic Display.

    Fonts currently in use by Traffic Display:
    ```
        figtree_semibold_48: lv.font_t <-- Figtree SemiBold
        figtree_semibold_28: lv.font_t <-- Figtree SemiBold
        figtree_semibold_22: lv.font_t <-- Figtree SemiBold
        figtree_semibold_16: lv.font_t <-- Figtree SemiBold
        figtree_semibold_12: lv.font_t <-- Figtree SemiBold
        inter_light_14: lv.font_t <-- Inter Light + Transport Type and
            Location icons
        inter_light_12: lv.font_t <-- Inter Light
    ```
    Fonts currently not in use by Traffic Display:
    ```
        icons_21: lv.font_t <-- Arrow indicator aimed downwards, which was
            meant to be rotated.
    ```
    """
    figtree_semibold_48: lv.font_t = None
    figtree_semibold_28: lv.font_t = None
    figtree_semibold_22: lv.font_t = None
    figtree_semibold_16: lv.font_t = None
    figtree_semibold_12: lv.font_t = None
    inter_light_14: lv.font_t = None
    inter_light_12: lv.font_t = None
    icons_21: lv.font_t = None

    @staticmethod
    def init():
        """
        init is a static method which initializes all the extra fonts that are
        available within Traffic Display as lv.font_t objects to their
        respective attributes. The font bin files are reached on the device
        from within filepath:
        ```
            "S:/trafficdisplay/fontsandimages/"
        ```
        """
        filepath = "S:/trafficdisplay/fontsandimages/"
        Fonts.figtree_semibold_48 = lv.binfont_create(
            filepath + "ui_font_my_figtree_semibold_48.bin"
        )
        Fonts.figtree_semibold_28 = lv.binfont_create(
            filepath + "ui_font_my_figtree_semibold_28.bin"
        )
        Fonts.figtree_semibold_22 = lv.binfont_create(
            filepath + "ui_font_my_figtree_semibold_22.bin"
        )
        Fonts.figtree_semibold_16 = lv.binfont_create(
            filepath + "ui_font_my_figtree_semibold_16.bin"
        )
        Fonts.figtree_semibold_12 = lv.binfont_create(
            filepath + "ui_font_my_figtree_semibold_12.bin"
        )
        Fonts.inter_light_14 = lv.binfont_create(
            filepath + "ui_font_my_inter_28pt_light_14.bin"
        )
        Fonts.inter_light_12 = lv.binfont_create(
            filepath + "ui_font_my_inter_28pt_light_12.bin"
        )
        Fonts.icons_21 = lv.binfont_create(
            filepath + "ui_font_icons_21.bin"
        )
