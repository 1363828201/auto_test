from module import *


class 采购管理_新增退货单_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/purchasingReturnGoodsManagement/addReturnGoodsOrder"

    @property
    def 主表格(self):
        return self.table("发货单号")

    def 退货(self, 入库单号=None):
        self.navigate()
        if not 入库单号:
            入库单号 = self.主表格.get_cell("入库单号", 1).text_content()
        self.主表格.get_cell("", 入库单号).click()
        self.click_button("填写退货单")
        退货单号 = f"auto入库单{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.page.get_by_text("退货单号").locator(f"xpath=/following::input[position()=1]").fill(退货单号)
        self.click_button("确定")
        return 退货单号





