from module import *


class 外协中心_品检列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/outSourcingManagement/acceptanceManagenment/qualityCheck"

    @property
    def 主表格(self):
        return self.table("外协单号")

    def 检验(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单名称", 0).text_content()
        检验按钮 = self.主表格.get_row_locator(订单单号).get_by_text("检 验")
        self.click_button(检验按钮)
        self.click_button("提交")





