from module import *


class 销售管理_需方退货单_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesCenter/replenishmentManagement/returnDemander"

    @property
    def 主表格(self):
        return self.table("退货单号")

    def 补货单表格(self):
        return self.table("单位")

    def 补货(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            补货按钮 = self.page.locator(".vxe-table--fixed-right-wrapper").locator('button:not([disabled])').get_by_text("补货", exact=True).first
            行号 = 补货按钮.locator("xpath=ancestor::tr[position()=1]").get_attribute("rowid")
            订单单号 = self.主表格.table_div.locator(f'//tr[@rowid="{行号}"]').locator("td").first.text_content()
        需补货数量 = self.主表格.get_cell("需补货数量", 订单单号).text_content()
        已补货数量 = self.主表格.get_cell("已补货数量", 订单单号).text_content()
        if 已补货数量 == "　":
            补货数量 = float(需补货数量)
        else:
            补货数量 = float(需补货数量) - float(已补货数量)
        行号 = self.主表格.get_row_locator(订单单号).get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(
            "button").get_by_text("补货", exact=True).click()
        补货单号 = f"auto补货单{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.page.get_by_text("发货单号").locator("input").first.fill(补货单号)
        self.page.locator(".ant-input-number-input").fill(str(补货数量))
        self.click_button("确定")
        expect(self.page.get_by_text("提交补货成功")).to_be_visible()
        return 补货单号







