from module import *


class 销售管理_设置发货流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesCenter/salesDeliveryManagement/deliveryProcess"

    def 不使用发货计划(self):
        self.navigate()
        self.page.get_by_text("不使用发货计划", exact=True).click()
        self.click_button("保存")

    def 使用发货计划(self):
        self.navigate()
        self.page.get_by_text("使用发货计划", exact=True).click()
        self.click_button("保存")





