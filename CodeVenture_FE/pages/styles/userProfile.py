from ...styles.colors import ColorEnum
from ...styles.typography import TypographyEnum

main = dict(
    **TypographyEnum.HEADING_2_MEDIUM.value,
)

detail = dict(
    color=ColorEnum.NEUTRAL_300.value,
)

username = dict(
    **TypographyEnum.HEADING_3_MEDIUM.value,
    **detail,
)

email = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    **detail,
)

block_wrapper = dict(
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
)

button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper,
    width="inherit",
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
    
)

button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper,
    width="inherit",
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
)

button_del = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper,
    width="inherit",
    color=ColorEnum.ERROR_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.ERROR_300.value}",
)

line = dict(
    border_bottom=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    width="680px",
)

form = dict(
    display="flex",
    justify_content="center",
    align_items="center",
    padding="4em",
    border_radius="24px",
    background=ColorEnum.NEUTRAL_600.value,
    border=f"1px solid {ColorEnum.NEUTRAL_400.value}"
)

class_img = dict(
    width="80px",
    border_radius="4px",
)

column_wrapper = dict(
    display="flex",
    width="100%",
    flex_wrap="wrap_content",
    gap="1em",
)

modal = dict(
    background_color = ColorEnum.NEUTRAL_500.value,
    min_width="auto",
    padding="4em",
    gap="2rem"
)

modal_content = dict(
    padding="0",
    width="inherit"
)

modal_heading = dict(
    **modal_content,
    **TypographyEnum.HEADING_1_MEDIUM.value,
)

modal_button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper,
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

modal_button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper,
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
)

label = dict(
    margin_bottom="8px"
)

input_field = dict(
    **block_wrapper,
)

error_input_field = dict(
    color=ColorEnum.ERROR_300.value,
    border_color=ColorEnum.ERROR_300.value,
)