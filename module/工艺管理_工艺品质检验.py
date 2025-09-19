from module import *


class 工艺管理_工艺品质检验_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processExecution/qualityManage/TestingQuality"

    @property
    def 主表格(self):
        return self.table("订单单号")

    def 综合检_合格(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).text_content()
        行号 = self.主表格.get_row_locator(订单单号).get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("检验").click()
        合格数量 = self.page.locator(".ant-input-number-input").get_attribute("aria-valuenow")
        self.page.get_by_text("合格").click()
        self.快捷操作_填写表单(合格数量=合格数量)
        self.click_button("提交")







