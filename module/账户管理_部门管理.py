from module import *


class 账户管理_部门管理_类(PageObject):
    def __init__(self, page):
        super().__init__(page)

    @property
    def 主表格(self):
        return self.table("部门名称")

    def 工艺流程设置_接收_移交方案(self, 用户名="aaaa", 密码="123456", 部门="技术部"):
        self.page.get_by_text("账户管理").click()
        self.page.wait_for_timeout(2_000)
        self.page.get_by_placeholder("请输入账号").fill(用户名)
        self.page.get_by_placeholder("请输入密码").fill(密码)
        self.click_button("登录")
        self.page.get_by_text("账户管理").click()
        self.page.get_by_text("部门列表").click()
        self.page.get_by_text(部门).locator("xpath=..").get_by_text("编辑").click()
        self.page.locator(".department-select").click()
        self.page.get_by_text("接收-移交方案").last.click()
        self.page.get_by_text("确认").locator("visible=true").click()

    def 工艺流程设置_接收_上机_移交方案(self, 用户名="aaaa", 密码="123789", 部门="技术部"):
        self.page.get_by_text("账户管理").click()
        self.page.get_by_placeholder("请输入账号").fill(用户名)
        self.page.get_by_placeholder("请输入密码").fill(密码)
        self.click_button("登录")
        self.page.get_by_text("账户管理").click()
        self.page.get_by_text("部门列表").click()
        self.page.get_by_text(部门).locator("xpath=..").get_by_text("编辑").click()
        self.page.locator(".department-select").click()
        self.page.get_by_text("接收-上机-移交方案").last.click()
        self.page.get_by_text("确认").locator("visible=true").click()

    def 工艺流程设置_接收方案(self, 用户名="aaaa", 密码="123456", 部门="技术部"):
        self.page.get_by_text("账户管理").click()
        self.page.get_by_placeholder("请输入账号").fill(用户名)
        self.page.get_by_placeholder("请输入密码").fill(密码)
        self.click_button("登录")
        self.page.get_by_text("账户管理").click()
        self.page.get_by_text("部门列表").click()
        self.page.get_by_text(部门).locator("xpath=..").get_by_text("编辑").click()
        self.page.locator(".department-select").click()
        self.page.get_by_text("接收方案").last.click()
        self.page.get_by_text("确认").locator("visible=true").click()

    def 工艺流程设置_接收方案使用二维码流转(self, 用户名="aaaa", 密码="123456", 部门="技术部"):
        self.page.get_by_text("账户管理").click()
        self.page.get_by_placeholder("请输入账号").fill(用户名)
        self.page.get_by_placeholder("请输入密码").fill(密码)
        self.click_button("登录")
        self.page.get_by_text("账户管理").click()
        self.page.get_by_text("部门列表").click()
        self.page.get_by_text(部门).locator("xpath=..").get_by_text("编辑").click()
        self.page.locator(".department-select").click()
        self.page.get_by_text("接收方案使用二维码流转").last.click()
        self.page.get_by_text("确认").locator("visible=true").click()





