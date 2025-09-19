from module import *


class 销售管理_设置接收流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesCenter/SalesSettingsManagement/receivingProcess"

    def 不走内部(self):
        self.navigate()
        self.page.get_by_text("接收订单-完成接收", exact=True).click()
        self.click_button("保存")

    def 自动走内部(self):
        self.navigate()
        self.page.get_by_text("接收订单-自动转成内部订单-完成接收", exact=True).click()
        self.click_button("保存")

    def 手动走内部(self):
        self.navigate()
        self.page.get_by_text("接收订单-手动转成内部订单-完成接收", exact=True).click()
        self.click_button("保存")





