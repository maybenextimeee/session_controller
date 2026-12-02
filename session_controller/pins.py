"""Начальная подборка карточек для текущего пользователя Windows."""

from session_controller import registry
from session_controller.targets import ACCOUNT_TARGET, BROWSER, WINDOWS_CREDENTIALS, Target


def initial_pins(targets: list[Target], installed: set[str]) -> list[str]:
    key = (r"Software\Microsoft\Windows\Shell\Associations\UrlAssociations"
           r"\https\UserChoice")
    prog_id = (registry.read_string(key, "ProgId") or "").lower()
    prefixes = (("chrome", "chrome"), ("msedge", "edge"), ("firefox", "firefox"),
                ("yandex", "yandex"), ("brave", "brave"), ("vivaldi", "vivaldi"),
                ("operagx", "opera_gx"), ("operastable", "opera"))
    browsers = [t.id for t in targets if t.kind == BROWSER]
    browser = next((name for prefix, name in prefixes if prog_id.startswith(prefix)
                    and name in browsers), None)
    if browser not in installed:
        fallback = browser or ("edge" if "edge" in browsers else next(iter(browsers), None))
        browser = next((name for name in browsers if name in installed), fallback)
    available = {t.id for t in targets}
    return [name for name in (browser, WINDOWS_CREDENTIALS.id, ACCOUNT_TARGET.id)
            if name in available]
