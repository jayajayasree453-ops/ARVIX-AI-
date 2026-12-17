
import os
import re
import subprocess
from pathlib import Path
from difflib import get_close_matches


KNOWN_APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "command prompt": "cmd.exe",
    "cmd": "cmd.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "powershell": "powershell.exe",
}

ALIASES = {
    "whats app": "whatsapp",
    "google chrome": "chrome",
    "vs code": "visual studio code",
    "vscode": "visual studio code",
    "code": "visual studio code",
    "edge": "microsoft edge",
}


def normalize_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def get_start_apps():
    """Get Windows registered Start Menu applications."""

    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-StartApps | Select-Object Name, AppID | ConvertTo-Json -Compress"
            ],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode != 0 or not result.stdout.strip():
            return []

        import json
        apps = json.loads(result.stdout)

        if isinstance(apps, dict):
            apps = [apps]

        return apps

    except Exception:
        return []


def get_start_menu_shortcuts():
    """Find traditional Windows Start Menu shortcuts."""

    folders = [
        Path(os.environ.get("APPDATA", ""))
        / "Microsoft/Windows/Start Menu/Programs",

        Path(os.environ.get("PROGRAMDATA", ""))
        / "Microsoft/Windows/Start Menu/Programs"
    ]

    shortcuts = []

    for folder in folders:
        if folder.exists():
            shortcuts.extend(folder.rglob("*.lnk"))

    return shortcuts


def open_application(app_name: str):
    """Open applications using Windows app registrations or shortcuts."""

    requested = app_name.strip().lower()

    if not requested:
        return "Please specify an application name."

    requested = ALIASES.get(requested, requested)

    # Open common desktop applications directly
    if requested in KNOWN_APPS:
        try:
            subprocess.Popen([KNOWN_APPS[requested]])
            return f"Opening {requested}."
        except Exception as error:
            return f"Unable to open application: {error}"

    search_name = normalize_name(requested)

    # Search registered Windows applications
    apps = get_start_apps()

    exact_matches = [
        app for app in apps
        if normalize_name(app.get("Name", "")) == search_name
    ]

    if exact_matches:
        selected = exact_matches[0]

        try:
            app_id = selected.get("AppID", "")
            if not app_id:
                return "Application ID was not found."

            subprocess.Popen(
                ["explorer.exe", f"shell:AppsFolder\\{app_id}"]
            )

            return f"Opening {selected['Name']}."

        except Exception as error:
            return f"Unable to open application: {error}"

    # Partial matching
    matches = [
        app for app in apps
        if search_name in normalize_name(app.get("Name", ""))
        or normalize_name(app.get("Name", "")) in search_name
    ]

    if len(matches) == 1:
        selected = matches[0]

        try:
            subprocess.Popen(
                ["explorer.exe", f"shell:AppsFolder\\{selected['AppID']}"]
            )
            return f"Opening {selected['Name']}."

        except Exception as error:
            return f"Unable to open application: {error}"

    if len(matches) > 1:
        return "Multiple applications matched. Please specify the full name."

    # Search Start Menu shortcuts
    shortcuts = get_start_menu_shortcuts()

    shortcut_map = {
        normalize_name(shortcut.stem): shortcut
        for shortcut in shortcuts
    }

    if search_name in shortcut_map:
        selected = shortcut_map[search_name]
    else:
        closest = get_close_matches(
            search_name,
            list(shortcut_map.keys()),
            n=1,
            cutoff=0.80
        )

        if not closest:
            return f"Application '{app_name}' was not found."

        selected = shortcut_map[closest[0]]

    try:
        os.startfile(str(selected))
        return f"Opening {selected.stem}."

    except Exception as error:
        return f"Unable to open application: {error}"



def close_application(app_name: str):
    """Gracefully close supported Windows applications."""

    close_apps = {
        "notepad": "notepad",
        "calculator": "Calculator",
        "paint": "mspaint",
        "chrome": "chrome",
        "google chrome": "chrome",
        "visual studio code": "Code",
        "vs code": "Code",
        "vscode": "Code",
        "microsoft edge": "msedge",
        "edge": "msedge",
        "whatsapp": "WhatsApp.Root",
        "whats app": "WhatsApp.Root",
    }

    app = app_name.strip().lower()
    process = close_apps.get(app)

    if not process:
        return f"Closing '{app_name}' is not supported yet."

    command = (
        f"Get-Process -Name '{process}' "
        "-ErrorAction SilentlyContinue | "
        "ForEach-Object { $_.CloseMainWindow() }"
    )

    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            timeout=10
        )

        if "True" in result.stdout:
            return f"Close request sent to {app_name}."

        return f"{app_name} is not running or could not be closed."

    except Exception as error:
        return f"Unable to close application: {error}"
