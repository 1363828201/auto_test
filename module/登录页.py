from module import *
from module.BasePage import PageObject


class 登录页_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        # self.url = "/user/login"
        self.url = "http://test.cloud.mould.cn/loginView"
        # self.url = "https://cloud.mould.cn/loginView"
        self.用户名输入框 = self.page.get_by_placeholder("请输入账号")
        self.密码输入框 = self.page.get_by_placeholder("请输入密码")

    def 登录(self, 用户名, 密码):
        self.navigate()
        self.用户名输入框.fill(用户名)
        self.密码输入框.fill(密码)
        self.click_button("登录")
