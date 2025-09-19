from module import *


class 工艺管理_流程设置_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processManagement/settings/ProcessSettings"
        self.验收配置 = self.page.get_by_text("验收配置")
        self.验收流程 = self.page.get_by_text("验收完成明细加工完成", exact=True)
        self.品检流程 = self.page.get_by_text("品质完成明细加工完成")
        self.品检验收流程 = self.page.get_by_text("品质且验收完成明细加工完成")
        self.提交 = "提交"

    def 工艺管理_验收流程(self):
        self.navigate()
        self.验收配置.click()
        self.验收流程.click()
        self.click_button(self.提交)

    def 工艺管理_品检流程(self):
        self.navigate()
        self.验收配置.click()
        self.品检流程.click()
        self.click_button(self.提交)

    def 工艺管理_品检验收流程(self):
        self.navigate()
        self.验收配置.click()
        self.品检验收流程.click()
        self.click_button(self.提交)






