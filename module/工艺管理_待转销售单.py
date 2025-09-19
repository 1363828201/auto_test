from module import *


class 工艺管理_待转销售单_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processManagement/orderManagement/salesOrderPending"

    @property
    def 主表格(self):
        return self.table("销售单号")

    def 部分转工艺单(self, 销售单号=None):
        self.navigate()
        if not 销售单号:
            销售单号 = self.主表格.get_cell("销售单号", 0).text_content()
        self.主表格.get_row_locator(销售单号).first.locator(".vxe-cell--checkbox").click()
        self.page.get_by_text("转发布订单").locator("xpath=..").check()
        self.page.locator(".ant-checkbox-wrapper").get_by_text("部分转").locator("xpath=..").check()
        self.click_button("批量转工艺")
        with self.page.expect_navigation():
            self.click_button("确定")
        return 销售单号

    def 全部转工艺单(self, 销售单号=None):
        self.navigate()
        if not 销售单号:
            销售单号 = self.主表格.get_cell("销售单号", 0).text_content()
        self.主表格.get_row_locator(销售单号).first.locator(".vxe-cell--checkbox").click()
        self.page.get_by_text("转发布订单").locator("xpath=..").check()
        self.page.locator(".ant-checkbox-wrapper").get_by_text("部分转").locator("xpath=..").uncheck()
        with self.page.expect_navigation():
            self.click_button("批量转工艺")
        return 销售单号








