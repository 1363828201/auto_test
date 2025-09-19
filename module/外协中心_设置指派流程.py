from module import *


class 外协中心_设置指派流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/outSourcingManagement/setting/config"

    def 自动指派(self):
        self.navigate()
        self.表单_radio选择(self.page.locator(".ant-radio-group"), "下单后系统自动指派")
        self.click_button("保存")

    def 手动指派(self):
        self.navigate()
        self.表单_radio选择(self.page.locator(".ant-radio-group"), "下单后按明细指派")
        self.click_button("保存")





