from ...styles.colors import ColorEnum
from ...styles.typography import TypographyEnum

align_start = dict(
    align_items="start",
    width="100%",
)

text_alt = dict(
    color=ColorEnum.BLACK.value,
)

block_wrapper = dict(
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
)

input_wrapper = dict(
    **align_start,
    gap="1.5em",
)

content_wrapper = dict(
    **align_start,
    gap="2em",
)

heading_def = dict(
    **TypographyEnum.HEADING_1_MEDIUM.value,
)
    
heading_emp = dict(
    **TypographyEnum.HEADING_2_MEDIUM.value,
    **text_alt,
    padding="8px 12px",
    background=ColorEnum.PURPLE_300.value,
    border_radius="16px",
)

heading_wrapper = dict(
    display="flex",
    align_items="center",
    flex_wrap="wrap",
)

heading_text_color = dict(
    **TypographyEnum.HEADING_1_MEDIUM.value,
    color=ColorEnum.PURPLE_100.value,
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

link = dict(
    color=ColorEnum.PURPLE_300.value,
    text_decoration="underline"
)

button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper,
    width="inherit",
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

alert_icon = dict(
    **text_alt,
)

alert_wrapper = dict(
    **text_alt,
    **block_wrapper,
)

success_alert = dict(
    **alert_wrapper,
    background=f"{ColorEnum.GREEN_300.value}BF",
)

error_alert = dict(
    **alert_wrapper,
    background=f"{ColorEnum.ERROR_200.value}BF",
)