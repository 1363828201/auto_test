from module import *


class 销售管理_内部订单列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesOrderList"

    @property
    def 主表格(self):
        return self.table("销售单号")

    @property
    def 新增生产任务单表单(self):
        return self.table("物料编码")

    def 生成生产任务单(self, 销售单号=None):
        self.navigate()
        if not 销售单号:
            销售单号 = self.主表格.get_cell("销售单号", 0).text_content()
        self.click_button("生成生产任务单")
        self.主表格.get_row_locator(销售单号).click()
        self.page.locator(".vxe-table--main-wrapper").locator(".vxe-table--fixed-left-wrapper").locator(
            ".vxe-table--body-wrapper").locator(
            ".vxe-cell--checkbox").first.click()
        with self.page.expect_popup() as new_page:
            self.click_button("确认")
        page_new = new_page.value
        self.page = page_new
        self.快捷操作_填写表格(self.新增生产任务单表单, 0, 生产数量="1")
        self.click_button("确定")

    def 生成生产需求单(self, 销售单号=None):
        self.navigate()
        if not 销售单号:
            销售单号 = self.主表格.get_cell("销售单号", 0).text_content()
        self.click_button("生成生产需求单")
        self.主表格.get_row_locator(销售单号).click()
        self.page.locator(".vxe-table--main-wrapper").locator(".vxe-table--fixed-left-wrapper").locator(
            ".vxe-table--body-wrapper").locator(
            ".vxe-cell--checkbox").first.click()
        with self.page.expect_popup() as new_page:
            self.click_button("确认")
            self.page.wait_for_timeout(2_000)
        page_new = new_page.value
        self.page = page_new
        self.click_button("确定")
        self.page.close()









