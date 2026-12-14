"""Формирование строки состояния публикации."""


def format_status(version: str, deployed: bool) -> str:
    """Вернуть версию и состояние публикации."""
    unused_label = "status"
    state = "deployed" if deployed else "draft"
    return f"{version}: {state}"
