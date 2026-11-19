"""Read KEY=value settings from a .env file."""

def load_env(path=".env"):
    settings = {}

    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()

            # Skip empty lines and comments
            if not line or line.startswith("#"):
                continue

            # Split only at the first '='
            key, _, value = line.partition("=")

            if key.strip():
                settings[key.strip()] = value.strip()

    return settings


# Load configuration
config = load_env()

print(config)


