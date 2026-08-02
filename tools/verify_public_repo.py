#!/usr/bin/env python3
"""Prüft, dass das öffentliche Repository keinen Flutter-Produktionscode enthält."""

from __future__ import annotations

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
ALLOWED_DART_DIRECTORY = ROOT / "code_samples"

FORBIDDEN_FILE_NAMES = {
    "pubspec.yaml",
    "pubspec.lock",
    "analysis_options.yaml",
    "key.properties",
    "local.properties",
    "google-services.json",
    "GoogleService-Info.plist",
    "gradlew",
    "gradlew.bat",
}

FORBIDDEN_DIRECTORY_NAMES = {
    ".dart_tool",
    ".idea",
    ".gradle",
    "build",
    "lib",
    "android",
    "ios",
    "web",
    "windows",
    "linux",
    "macos",
    "test",
    "integration_test",
}

FORBIDDEN_SUFFIXES = {
    ".apk",
    ".aab",
    ".ipa",
    ".jks",
    ".keystore",
    ".p12",
    ".pem",
    ".mobileprovision",
}

IGNORED_DIRECTORY_NAMES = {
    ".git",
}


def is_inside(path: Path, directory: Path) -> bool:
    try:
        path.resolve().relative_to(directory.resolve())
        return True
    except ValueError:
        return False


def main() -> int:
    violations: list[str] = []

    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)

        if any(part in IGNORED_DIRECTORY_NAMES for part in relative.parts):
            continue

        if path.is_dir():
            if path.name in FORBIDDEN_DIRECTORY_NAMES:
                violations.append(f"Verbotener Projektordner: {relative}")
            continue

        if path.name in FORBIDDEN_FILE_NAMES:
            violations.append(f"Verbotene Projekt- oder Geheimnisdatei: {relative}")

        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            violations.append(f"Verbotenes Build- oder Schlüsselartefakt: {relative}")

        if path.suffix.lower() == ".dart" and not is_inside(
            path,
            ALLOWED_DART_DIRECTORY,
        ):
            violations.append(
                f"Dart-Datei außerhalb des freigegebenen Beispielordners: {relative}"
            )

    if violations:
        print("Portfolio-Sicherheitsprüfung FEHLGESCHLAGEN:\n")
        for violation in sorted(set(violations)):
            print(f"- {violation}")
        return 1

    print("Portfolio-Sicherheitsprüfung OK.")
    print("Keine typischen privaten Flutter-Projektdateien gefunden.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
