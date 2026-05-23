import tomllib
from pathlib import Path
from typing import Any

# Default path to config.toml in the project root
DEFAULT_CONFIG_PATH = Path(__file__).parent.parent / "config.toml"

def load_config(filepath: Path | str = DEFAULT_CONFIG_PATH) -> dict[str, Any]:
    """
    Load the application configuration from a TOML file.
    
    Args:
        filepath: Path to the TOML configuration file.
        
    Returns:
        A dictionary containing the parsed configuration.
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"Configuration file not found: {filepath}")
        
    with open(filepath, "rb") as f:
        return tomllib.load(f)

def get_nikud_colors(config: dict[str, Any] | None = None) -> dict[str, str]:
    """
    Get the nikud color mapping from the configuration.
    
    Args:
        config: Optional configuration dictionary. If None, loads from default path.
        
    Returns:
        Dictionary mapping nikud names to their color codes.
    """
    if config is None:
        config = load_config()
    return config.get("nikud", {}).get("colors", {})
