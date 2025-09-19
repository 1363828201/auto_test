from module import *


class 工艺管理_出货列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processManagement/orderShipmentManagement/shipmentList"

    @property
    def 主表格(self):
        return self.table("订单单号/名称")

    def 出货(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).text_content()
        for i in range(self.主表格.get_row_locator(订单单号).count()):
            行号 = self.主表格.get_row_locator(订单单号).nth(i).get_attribute("rowid")
            self.page.locator(".vxe-table--fixed-left-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(
                ".vxe-cell--checkbox").click()
        self.click_button("出货")
        self.click_button("确认")
        return 订单单号





