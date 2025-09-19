from module import *


class 外协中心_订单验收_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/outSourcingManagement/acceptanceManagenment"

    @property
    def 主表格(self):
        return self.table("外协单号")

    def 验收(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单名称", 0).text_content()
        for i in range(self.主表格.get_row_locator(订单单号).count()):
            行号 = self.主表格.get_row_locator(订单单号).nth(i).get_attribute("rowid")
            self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("验收").click()
        self.click_button("验收")
        return 订单单号





