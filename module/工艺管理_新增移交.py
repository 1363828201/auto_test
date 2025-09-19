from module import *


class 工艺管理_新增移交_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processExecution/transferManage/AddNewTransfer"

    @property
    def 主表格(self):
        return self.table("订单类型")

    def 移交(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).text_content()
        for i in range(self.主表格.get_row_locator(订单单号).count()):
            行号 = self.主表格.get_row_locator(订单单号).nth(i).get_attribute("rowid")
            self.page.locator(".vxe-table--fixed-left-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(
                ".vxe-cell--checkbox").click()
        self.click_button("提交")
        return 订单单号

    def 搜索移交(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).locator("span").text_content()
        self.page.get_by_placeholder("订单单号/名称").fill(订单单号)
        self.click_button("搜索")
        self.page.get_by_text("100 条/页").click()
        self.page.get_by_text("300 条/页").click()
        self.page.locator(".vxe-table--fixed-wrapper").get_by_title("全选/取消").click()
        self.click_button("提交")
        self.page.wait_for_selector(".ant-spin-spinning", state="hidden", timeout=500000)
        return 订单单号





