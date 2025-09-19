from module import *


class 采购管理_待品检_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/purchasingReceiptManagement/purchasingWaitQuality"

    @property
    def 主表格(self):
        return self.table("发货单号")

    def 检验_退货_特采_合格(self, 采购单号=None):
        self.navigate()
        if not 采购单号:
            采购单号 = self.主表格.get_cell("采购单号", 0).text_content()
        for i in range(self.主表格.get_row_locator(采购单号).count()):
            行号 = self.主表格.get_row_locator(采购单号).nth(i).get_attribute("rowid")
            self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("检验").click()
            品检数量 = int(self.page.locator(".ant-input-number-input").get_attribute("aria-valuenow"))
            self.page.get_by_label("不合格").check()
            self.page.get_by_label("特采").check()
            self.page.get_by_label("合格", exact=True).check()
            不合格数量 = str(品检数量 / 5)
            特采数量 = str(品检数量 * (3 / 10))
            合格数量 = str(品检数量 / 2)
            self.快捷操作_填写表单(不合格数量=不合格数量, 特采数量=特采数量, 扣款百分比="20", 合格数量=合格数量)
            self.click_button("确认")
            expect(self.page.get_by_text("提交成功")).to_be_visible()

    def 检验_合格(self, 采购单号=None):
        self.navigate()
        if not 采购单号:
            采购单号 = self.主表格.get_cell("采购单号", 0).text_content()
        行号 = self.主表格.get_row_locator(采购单号).first.get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("检验").click()
        品检数量 = self.page.locator(".ant-input-number-input").get_attribute("aria-valuenow")
        self.page.get_by_label("合格", exact=True).check()
        self.快捷操作_填写表单(合格数量=品检数量)
        self.click_button("确认")
        expect(self.page.get_by_text("提交成功")).to_be_visible()





