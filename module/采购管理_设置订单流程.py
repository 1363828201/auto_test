from module import *


class 采购管理_设置订单流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/settings/technologicalProcess"

    def 收货_品检_入库(self):
        self.navigate()
        self.page.get_by_text("供应商【发货】后，需方需要先进行【收货】后，再经过【品质检验】后才能再进行【申请入库】操作").click()
        self.click_button("保存")

    def 品检_入库(self):
        self.navigate()
        self.page.get_by_text("供应商【发货】后，需方经过【品质检验】后，再进行【申请入库】操作").click()
        self.click_button("保存")

    def 收货_入库(self):
        self.navigate()
        self.page.get_by_text("供应商【发货】后，需方需要先进行【收货】后，再进行【申请入库】操作").click()
        self.click_button("保存")

    def 直接入库(self):
        self.navigate()
        self.page.get_by_text("供应商【发货】后，直接进行【申请入库】操作").click()
        self.click_button("保存")





