from module import *


class 机加工销售中心_全部订单_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/sourcingManagement/orderManagement/orderList"

    @property
    def 主表格(self):
        return self.table("销售单号")

    def 接收(self, 订单单号=None):
        self.navigate()
        self.page.get_by_role("tab").get_by_text("客户工艺订单").click()
        self.page.get_by_role("tab").get_by_text("待接收").click()
        if not 订单单号:
            if self.主表格.get_cell("订单单号", 0).text_content() == "　":
                订单单号 = self.主表格.get_cell("销售单号", 0).text_content()
            else:
                订单单号 = self.主表格.get_cell("订单单号", 0).text_content()
        for i in range(self.主表格.get_row_locator(订单单号).count()):
            if self.主表格.get_row_locator(订单单号).count():
                行号 = self.主表格.get_row_locator(订单单号).first.get_attribute("rowid")
                self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("接收").click()
                self.click_button("确定")
                self.page.wait_for_timeout(2_000)







