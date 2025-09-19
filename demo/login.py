from playwright.sync_api import Page

def test_login(page:Page):
    page.goto(url="http://test.cloud.mould.cn/loginView")
    page.wait_for_timeout(3_000)