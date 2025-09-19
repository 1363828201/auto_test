from module import *


class 销售管理_设置转工艺流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesCenter/SalesSettingsManagement/transferTechnologyAllocation"

    def 自动转(self):
        self.navigate()
        self.page.get_by_text("自动转，要进行内部加工管理").click()
        self.click_button("保存")

    def 手动转(self):
        self.navigate()
        self.page.get_by_text("接收订单-自动转成内部订单-完成接收").click()
        self.click_button("保存")






