"""Формирование строки состояния публикации."""


def format_status(version: str, deployed: bool) -> str:
    """Вернуть версию и состояние публикации."""
    state = "deployed" if deployed else "draft"
    return f"Version {version}: {state}"
