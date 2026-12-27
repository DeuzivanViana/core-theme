"""Color math shared by the targets."""


def with_alpha(hex_color: str, alpha: float) -> str:
    """`#RRGGBB` plus an alpha from 0 to 1, as `#RRGGBBAA`."""
    return f"#{hex_color.lstrip('#')[:6]}{round(alpha * 255):02X}"


def luminance(hex_color: str) -> float:
    """Relative luminance (WCAG 2.x)."""
    h = hex_color.lstrip("#")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(first: str, second: str) -> float:
    """WCAG contrast ratio between two hex colors."""
    dark, light = sorted([luminance(first), luminance(second)])
    return (light + 0.05) / (dark + 0.05)
