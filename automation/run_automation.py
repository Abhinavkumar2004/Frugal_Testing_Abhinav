from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List

import subprocess

import imageio_ffmpeg
from playwright.sync_api import Page, expect, sync_playwright

BASE_DIR = Path(__file__).resolve().parent.parent
AUTOMATION_DIR = BASE_DIR / "automation"
SCREENSHOTS_DIR = AUTOMATION_DIR / "screenshots"
VIDEO_DIR = AUTOMATION_DIR / "video"
VIDEO_RAW_DIR = VIDEO_DIR / "raw"
LOG_PATH = AUTOMATION_DIR / "automation_logs.txt"
VIDEO_OUTPUT = VIDEO_DIR / "automation_video.mp4"

SCREENSHOT_NAMES = {
    "initial": "initial-state.png",
    "error": "error-state.png",
    "success": "success-state.png",
    "dropdown": "dropdown_logic.png",
    "password": "password_strength.png",
}


def ensure_directories() -> None:
    for directory in [SCREENSHOTS_DIR, VIDEO_DIR, VIDEO_RAW_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
    LOG_PATH.write_text("", encoding="utf-8")


def log_step(message: str) -> None:
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    entry = f"[{timestamp}] {message}"
    print(entry)
    with LOG_PATH.open("a", encoding="utf-8") as handler:
        handler.write(entry + "\n")


def capture(page: Page, key: str) -> Path:
    filename = SCREENSHOT_NAMES.get(key, f"{key}.png")
    target = SCREENSHOTS_DIR / filename
    page.screenshot(path=str(target), full_page=True)
    log_step(f"Screenshot stored: {filename}")
    return target


def wait_for_app(page: Page) -> None:
    page.wait_for_selector(
        "#country option[value='india']",
        timeout=10000,
        state="attached",
    )


def base_form_data() -> Dict[str, str]:
    return {
        "firstName": "Aarav",
        "lastName": "Patel",
        "email": "aarav.patel@example.com",
        "phone": "+91 91234 56780",
        "age": "22",
        "gender": "male",
        "address": "11 Residency Road\nBengaluru",
        "country": "india",
        "state": "karnataka",
        "city": "bengaluru",
        "password": "Strong@123",
        "confirmPassword": "Strong@123",
    }


def fill_form(page: Page, data: Dict[str, str], skip: List[str] | None = None) -> None:
    skip = skip or []
    for field, value in data.items():
        if field in skip:
            continue
        selector = {
            "gender": f"input[name='gender'][value='{value}']",
            "country": "#country",
            "state": "#state",
            "city": "#city",
        }.get(field, f"#{field}")

        if field == "gender":
            page.check(selector)
        elif field in {"country", "state", "city"}:
            page.select_option(selector, value)
        else:
            page.fill(selector, value)

    if "terms" not in skip:
        page.check("#terms")


def attempt_submit(page: Page) -> None:
    page.evaluate("document.getElementById('registrationForm').requestSubmit()")
    log_step("Submit request triggered via requestSubmit().")


def flow_negative(page: Page) -> None:
    log_step("Flow A: Negative scenario started.")
    data = base_form_data()
    fill_form(page, data, skip=["lastName"])
    expect(page.locator("#submitButton")).to_be_disabled()
    attempt_submit(page)
    expect(page.locator("#aggregatedErrors")).to_be_visible()
    last_name_error = page.locator("#lastNameError")
    expect(last_name_error).to_contain_text("required")
    capture(page, "error")
    log_step("Flow A: Negative scenario completed.")


def flow_positive(page: Page) -> None:
    log_step("Flow B: Positive scenario started.")
    data = base_form_data()
    fill_form(page, data)
    expect(page.locator("#submitButton")).to_be_enabled()
    attempt_submit(page)
    modal = page.locator("#successModal")
    expect(modal).to_be_visible()
    capture(page, "success")
    page.click("#closeModalButton")
    expect(modal).to_be_hidden()
    log_step("Flow B: Positive scenario completed.")


def flow_logic(page: Page) -> None:
    log_step("Flow C: Form logic validation started.")
    page.select_option("#country", "usa")
    expect(page.locator("#state option")).to_have_count(4)
    page.select_option("#state", "texas")
    expect(page.locator("#city option")).to_have_count(4)
    page.select_option("#city", "austin")
    capture(page, "dropdown")

    page.fill("#password", "weak")
    expect(page.locator("#passwordStrength")).to_contain_text("Weak")
    page.fill("#confirmPassword", "weakish")
    expect(page.locator("#confirmPasswordError")).to_contain_text("match")
    capture(page, "password")
    expect(page.locator("#submitButton")).to_be_disabled()
    log_step("Flow C: Form logic validation completed.")


def convert_video(raw_video: Path) -> None:
    if not raw_video.exists():
        log_step("No raw video file found; skipping conversion.")
        return
    ffmpeg_binary = imageio_ffmpeg.get_ffmpeg_exe()
    VIDEO_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    command = [
        ffmpeg_binary,
        "-y",
        "-i",
        str(raw_video),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        str(VIDEO_OUTPUT),
    ]
    subprocess.run(command, check=True, capture_output=True)
    log_step(f"Automation video exported to {VIDEO_OUTPUT.name}.")


def main() -> None:
    ensure_directories()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(record_video_dir=str(VIDEO_RAW_DIR))
        page = context.new_page()
        page.on(
            "console",
            lambda msg: log_step(f"Console[{msg.type}] {msg.text}"),
        )
        page.on(
            "pageerror",
            lambda exc: log_step(f"PageError {exc}"),
        )
        url = (BASE_DIR / "index.html").resolve().as_uri()
        page.goto(url)
        wait_for_app(page)
        log_step(f"Page loaded: {url}")
        capture(page, "initial")

        flow_negative(page)
        page.reload()
        wait_for_app(page)
        flow_positive(page)
        page.reload()
        wait_for_app(page)
        flow_logic(page)

        page_video = page.video
        page.close()
        raw_video_path = Path(page_video.path())
        context.close()
        browser.close()

    convert_video(raw_video_path)
    log_step("Automation run finished successfully.")


if __name__ == "__main__":
    main()

