from module import *


class 采购管理_品检记录_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/purchasingReceiptManagement/purchasingQualityList"

    @property
    def 主表格(self):
        return self.table("发货单号")

    def 退货(self, 发货单号=None):
        self.navigate()
        if not 发货单号:
            发货单号 = self.主表格.get_cell("发货单号", 0).text_content()
        行号 = self.主表格.get_row_locator(发货单号).get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text(
            "退货").click()
        # 不合格数量 = self.locators().表单项中包含操作元素的最上级div("不合格数量").last.text_content()
        # 已退货数量 = self.locators().表单项中包含操作元素的最上级div("已退货数量").last.text_content()
        # if 已退货数量 == "":
        #     补货数量 = float(不合格数量)
        # else:
        #     补货数量 = float(不合格数量) - float(已退货数量)
        退货单号 = f"auto退货单{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        # self.快捷操作_填写表单(退货单号=退货单号, 补货数量=str(补货数量))
        self.click_button("确定")
        expect(self.page.get_by_text("操作成功")).to_be_visible()
        return 退货单号





