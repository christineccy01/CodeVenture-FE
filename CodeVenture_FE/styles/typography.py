from enum import Enum

class TypographyEnum(Enum):
    """Enum for typography styles."""
    DISPLAY_1_MEDIUM = dict(
        font_size="4em",
        font_weight=500,
        letter_spacing="1.6px",
    )
    DISPLAY_1_BOLD = dict(
        font_size="4em",
        font_weight=700,
        letter_spacing="1.6px",
    )

    DISPLAY_2_MEDIUM = dict(
        font_size="3.5em",
        font_weight=500,
        letter_spacing="1.4px",
    )
    DISPLAY_2_BOLD = dict(
        font_size="3.5em",
        font_weight=700,
        letter_spacing="1.4px",
    )

    HEADING_1_MEDIUM = dict(
        font_size="3em",
        font_weight=500,
        letter_spacing="1.2px",
    )
    HEADING_1_BOLD = dict(
        font_size="3em",
        font_weight=700,
        letter_spacing="1.2px",
    )

    HEADING_2_MEDIUM = dict(
        font_size="2.5em",
        font_weight=500,
        letter_spacing="1px",
    )
    HEADING_2_BOLD = dict(
        font_size="2.5em",
        font_weight=700,
        letter_spacing="1px",
    )

    HEADING_3_MEDIUM = dict(
        font_size="2.25em",
        font_weight=500,
        letter_spacing="0.9px",
    )
    HEADING_3_BOLD = dict(
        font_size="2.25em",
        font_weight=700,
        letter_spacing="0.9px",
    )

    HEADING_4_MEDIUM = dict(
        font_size="2em",
        font_weight=500,
        letter_spacing="0.8px",
    )
    HEADING_4_BOLD = dict(
        font_size="2em",
        font_weight=700,
        letter_spacing="0.8px",
    )

    HEADING_5_MEDIUM = dict(
        font_size="1.5em",
        font_weight=500,
        letter_spacing="0.6px",
    )
    HEADING_5_BOLD = dict(
        font_size="1.5em",
        font_weight=700,
        letter_spacing="0.6px",
    )

    HEADING_6_MEDIUM = dict(
        font_size="1em",
        font_weight=500,
        letter_spacing="0.4px",
    )
    HEADING_6_BOLD = dict(
        font_size="1em",
        font_weight=700,
        letter_spacing="0.4px",
    )

    PARAGRAPH_1_MEDIUM = dict(
        font_size="0.875em",
        font_weight=500,
        letter_spacing="0.7px",
    )
    PARAGRAPH_1_BOLD = dict(
        font_size="0.875em",
        font_weight=700,
        letter_spacing="0.7px",
    )

    PARAGRAPH_2_MEDIUM = dict(
        font_size="0.75em",
        font_weight=500,
        letter_spacing="0.9px",
    )
    PARAGRAPH_2_BOLD = dict(
        font_size="0.75em",
        font_weight=700,
        letter_spacing="0.9px",
    )
