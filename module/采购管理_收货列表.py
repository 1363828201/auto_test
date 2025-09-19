from module import *


class 采购管理_收货列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/purchasingReceiptManagement/purchasingReceiptList"

    @property
    def 主表格(self):
        return self.table("发货单号")

    def 收货(self, 采购单号or入库单号=None):
        self.navigate()
        if not 采购单号or入库单号:
            采购单号or入库单号 = self.主表格.get_cell("采购单号", 0).text_content()
        行号 = self.主表格.get_row_locator(采购单号or入库单号).first.get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("收货", exact=True).click()
        if self.page.locator(".ant-checkbox-input").count():
            self.page.locator(".vxe-table--main-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(
                ".ant-checkbox-input").first.click()
            self.page.locator(".vxe-table--fixed-wrapper").get_by_text("确定").click()
        self.click_button("确定")
        expect(self.page.get_by_text("提交成功")).to_be_visible()





