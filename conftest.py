from pathlib import Path

import allure
import pytest
from playwright.sync_api import sync_playwright, Browser, ViewportSize, BrowserContext, Page

from core.config import register_url

from pages.register_page import RegisterPage


@pytest.fixture(scope="session")
def browser():
    """Создает браузер для всей сессии тестов."""
    with sync_playwright() as p:
        # firefox, webkit
        browser = p.chromium.launch(
            headless=False,                 # True для запуска в headless-режиме
            args=[
                "--no-sandbox",             # Для CI/CD
                "--disable-dev-shm-usage"   # Для Docker
            ]
        )

        yield browser

        browser.close()

@pytest.fixture
def context(browser: Browser, request):
    """Создает новый контекст браузера для каждого теста с поддержкой загрузок."""
    context = browser.new_context(
        viewport=ViewportSize(width=1920, height=1080),
    )

    context.set_default_timeout(10000)  # Дефолтные ожидания
    context.tracing.start(screenshots=True, snapshots=True, sources=True) # Запуск трейсинга

    yield context

    # статус теста
    rep_call = getattr(request.node, "rep_call", None)
    rep_setup = getattr(request.node, "rep_setup", None)
    failed = (rep_setup and rep_setup.failed) or (rep_call and rep_call.failed)

    # всегда останавливаем tracing, иначе на PASS файла не будет
    trace_path = Path(
        request.config.rootpath) / f"{request.node.nodeid.replace('::', '__').replace('/', '_')}_trace.zip"
    try:
        context.tracing.stop(path=str(trace_path))
        if failed and trace_path.exists():
            allure.attach.file(
                str(trace_path),
                name="Playwright Trace",
                attachment_type=allure.attachment_type.ZIP
            )
    finally:
        if trace_path.exists():
            trace_path.unlink(missing_ok=True)

        context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext, request):
    """Создает новую страницу для каждого теста."""
    page = context.new_page()

    yield page

    # скрин только на fail (setup/call)
    rep_call = getattr(request.node, "rep_call", None)
    rep_setup = getattr(request.node, "rep_setup", None)
    failed = (rep_setup and rep_setup.failed) or (rep_call and rep_call.failed)

    if failed:
        allure.attach(
            page.screenshot(full_page=True),
            name="Screenshot full page",
            attachment_type=allure.attachment_type.PNG
        )

    page.close()

@pytest.fixture(scope="function")
def register_page(page: Page):
    page.goto(register_url())
    return RegisterPage(page)