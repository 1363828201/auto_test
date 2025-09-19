from module import *


class 机加工销售中心_出货订单_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/sourcingManagement/soucingShipment/orderShipment"

    @property
    def 主表格(self):
        return self.table("外协单号")

    def 出货(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            if self.主表格.get_cell("订单单号", 0).text_content() == "　":
                订单单号 = self.主表格.get_cell("销售单号", 0).text_content()
            else:
                订单单号 = self.主表格.get_cell("订单单号", 0).text_content()
        for i in range(self.主表格.get_row_locator(订单单号).count()):
            self.主表格.get_row_locator(订单单号).nth(i).locator(".vxe-cell--checkbox").click()
        self.click_button("提交")
        self.page.wait_for_timeout(2_000)






