from module import *


class 采购管理_待入库列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/purchasingReceiptManagement/purchasingWaitWarehousingList"
        self.入库单号 = self.page.get_by_placeholder("如不填写，则系统自动生成")

    @property
    def 主表格(self):
        return self.table("发货单号")

    def 申请入库(self, 发货单号=None):
        self.navigate()
        if not 发货单号:
            发货单号 = self.主表格.get_cell("发货单号", 1).text_content()
        行号 = self.主表格.get_row_locator(发货单号).get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text(
            "申请入库").click()
        入库单号 = f"auto入库单{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.快捷操作_填写表单(入库单号=入库单号)
        self.click_button("确定")
        return 入库单号

    def 批量入库(self, 采购单号=None):
        self.navigate()
        self.click_button("批量入库")
        if 采购单号:
            明细数 = self.主表格.get_row_locator(采购单号).count()
            for i in range(明细数):
                行号 = self.主表格.get_row_locator(采购单号).nth(i).get_attribute("rowid")
                self.page.locator(".vxe-table--main-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(".vxe-cell--checkbox").click()
        else:
            采购单号 = self.主表格.get_cell("采购单号", 0).text_content()
            明细数 = self.主表格.get_row_locator(采购单号).count()
            for i in range(明细数):
                行号 = self.主表格.get_row_locator(采购单号).nth(i).get_attribute("rowid")
                self.page.locator(".vxe-table--main-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(".vxe-cell--checkbox").click()
        self.click_button("批量入库")
        入库单号 = f"auto入库单{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.入库单号.fill(入库单号)
        self.click_button("确定")
        return 入库单号





