from module import *


class 销售管理_订单列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesCenter/salesOrderManagement/salesOrderList"

    @property
    def 主表格(self):
        return self.table("供应链销售单号")

    def 接收(self, 采购订单号=None):
        self.navigate()
        if not 采购订单号:
            采购订单号 = self.主表格.get_cell("供应链销售单号", 0).text_content()
        self.主表格.get_row_locator(采购订单号).get_by_text("接收").click()
        self.click_button("确定")







