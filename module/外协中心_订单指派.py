from module import *
from utils.my_date import *

class 外协中心_订单指派_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/outSourcingManagement/orderManagement/outSourcingOrderAssigned"

    @property
    def 主表格(self):
        return self.table("外协单号", 0)

    @property
    def 指派表(self):
        return self.table("金额", 0)

    @property
    def 指派表右侧固定(self):
        return self.table("金额", 1)

    def 指派(self, 订单单号=None, 供应商="外协测试A"):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单名称", 0).text_content()
        self.主表格.get_cell("", 订单单号).click()
        for i in range(self.指派表.get_row_locator(订单单号).count()):
            self.快捷操作_填写表格(self.指派表右侧固定, i, 工艺交期="30", 当前供应商=供应商)
        self.click_button("提交")
        self.page.wait_for_timeout(2_000)




